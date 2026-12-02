#!/usr/bin/env python3
"""Update source rules for official Tailscale STUN and DERP endpoints."""

from __future__ import annotations

import argparse
import ipaddress
import json
import os
import re
import tempfile
import time
import urllib.request
from dataclasses import dataclass
from pathlib import Path


DERP_MAP_URL = "https://controlplane.tailscale.com/derpmap/default"
RULE_DIR = Path(__file__).resolve().parent.parent / "rule"
OUTPUT_FILE = RULE_DIR / "Tailscale_STUN.list"
DIRECT_FILE = RULE_DIR / "Custom_Direct.list"
DIRECT_BEGIN = "# BEGIN Tailscale DERP and STUN"
DIRECT_END = "# END Tailscale DERP and STUN"
HOSTNAME = re.compile(r"[a-z0-9-]+(?:\.[a-z0-9-]+)+")
USER_AGENT = "Custom_OpenClash_Rules/Tailscale STUN updater"
IPAddress = ipaddress.IPv4Address | ipaddress.IPv6Address


@dataclass(frozen=True)
class DerpRules:
    stun_addresses: tuple[IPAddress, ...]
    direct_addresses: tuple[IPAddress, ...]
    direct_domains: tuple[str, ...]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="validate the existing rules without downloading")
    args = parser.parse_args()

    direct_content = DIRECT_FILE.read_bytes().decode("utf-8")
    before, managed, after = split_direct_section(direct_content)

    if args.check:
        stun_content = OUTPUT_FILE.read_text(encoding="utf-8-sig")
        validate_output(stun_content)
        validate_direct_section(managed, stun_content)
        print(f"Validated {OUTPUT_FILE} and the Tailscale section of {DIRECT_FILE}.")
        return 0

    rules = parse_derp_map(download())
    newline = "\r\n" if before.endswith("\r\n") else "\n"
    managed = render_direct_section(rules).replace("\n", newline)
    outputs = (
        (OUTPUT_FILE, render(rules.stun_addresses)),
        (DIRECT_FILE, before + managed + after),
    )
    for path, content in outputs:
        if path.exists() and path.read_bytes() == content.encode("utf-8"):
            print(f"{path} is already up to date.")
            continue
        write_atomic(path, content)
        print(f"Updated {path}.")
    return 0


def download() -> str:
    request = urllib.request.Request(DERP_MAP_URL, headers={"User-Agent": USER_AGENT})
    last_error: Exception | None = None
    for attempt in range(1, 4):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return response.read().decode("utf-8-sig")
        except Exception as exc:
            last_error = exc
            if attempt < 3:
                time.sleep(attempt * 2)
    raise RuntimeError(f"failed to download {DERP_MAP_URL}: {last_error}") from last_error


def parse_derp_map(content: str) -> DerpRules:
    data = json.loads(content)
    if not isinstance(data, dict) or not isinstance(data.get("Regions"), dict) or not data["Regions"]:
        raise ValueError("DERP map must contain a non-empty Regions object")

    stun_addresses: set[IPAddress] = set()
    direct_addresses: set[IPAddress] = set()
    direct_domains: set[str] = set()
    for region in data["Regions"].values():
        if not isinstance(region, dict) or not isinstance(region.get("Nodes"), list):
            raise ValueError("DERP region must contain a Nodes array")
        for node in region["Nodes"]:
            if not isinstance(node, dict):
                raise ValueError("DERP node must be an object")
            port = node.get("STUNPort", 0)
            if type(port) is not int or not -1 <= port <= 65535:
                raise ValueError(f"invalid STUN port: {port!r}")
            stun_only = node.get("STUNOnly", False)
            if type(stun_only) is not bool:
                raise ValueError(f"invalid STUNOnly flag: {stun_only!r}")
            if stun_only and port == -1:
                continue
            hostname = node.get("HostName")
            if not isinstance(hostname, str):
                raise ValueError(f"invalid DERP hostname: {hostname!r}")
            hostname = hostname.removesuffix(".").lower()
            if not HOSTNAME.fullmatch(hostname):
                raise ValueError(f"invalid DERP hostname: {hostname!r}")
            direct_domains.add(hostname)

            for version in (4, 6):
                value = node.get(f"IPv{version}", "")
                if value in ("", "none"):
                    continue
                if not isinstance(value, str):
                    raise ValueError(f"invalid IPv{version} address: {value!r}")
                address = ipaddress.ip_address(value)
                if address.version != version or not address.is_global or address.is_multicast:
                    raise ValueError(f"expected public IPv{version} address: {value!r}")
                direct_addresses.add(address)
                # A missing or zero port means 3478. The direct list also covers DERP with STUN disabled.
                if port in (0, 3478):
                    stun_addresses.add(address)

    if not stun_addresses:
        raise ValueError("DERP map contains no public addresses for standard STUN")
    return DerpRules(
        stun_addresses=tuple(sorted(stun_addresses, key=lambda address: (address.version, int(address)))),
        direct_addresses=tuple(sorted(direct_addresses, key=lambda address: (address.version, int(address)))),
        direct_domains=tuple(sorted(direct_domains)),
    )


def split_direct_section(content: str) -> tuple[str, str, str]:
    lines = content.splitlines(keepends=True)
    starts = [i for i, line in enumerate(lines) if line.rstrip("\r\n") == DIRECT_BEGIN]
    ends = [i for i, line in enumerate(lines) if line.rstrip("\r\n") == DIRECT_END]
    if len(starts) != 1 or len(ends) != 1 or starts[0] >= ends[0]:
        raise ValueError("Custom_Direct.list must contain one ordered Tailscale DERP and STUN section")
    start, end = starts[0], ends[0]
    return "".join(lines[:start + 1]), "".join(lines[start + 1:end]), "".join(lines[end:])


def render_address_rules(addresses: tuple[IPAddress, ...]) -> list[str]:
    return [
        f"{'IP-CIDR6' if address.version == 6 else 'IP-CIDR'},{address}/{address.max_prefixlen},no-resolve"
        for address in addresses
    ]


def render(addresses: tuple[IPAddress, ...]) -> str:
    lines = [
        "# NAME: Tailscale_STUN",
        "# REPO: https://github.com/Aethersailor/Custom_OpenClash_Rules",
        "# AUTO-GENERATED: py/update_tailscale_stun.py",
        f"# SOURCE: {DERP_MAP_URL}",
        "# SCOPE: Public default-map STUN nodes on UDP 3478; combine with protocol and port rules.",
        "",
        *render_address_rules(addresses),
    ]
    return "\n".join(lines) + "\n"


def render_direct_section(rules: DerpRules) -> str:
    lines = [
        f"# {DERP_MAP_URL}",
        *(f"DOMAIN,{hostname}" for hostname in rules.direct_domains),
        *render_address_rules(rules.direct_addresses),
    ]
    return "\n".join(lines) + "\n"


def validate_direct_section(section: str, stun_content: str) -> None:
    rules = [line.strip() for line in section.splitlines() if line.strip() and not line.lstrip().startswith("#")]
    domains = [rule.removeprefix("DOMAIN,") for rule in rules if rule.startswith("DOMAIN,")]
    if not domains or domains != sorted(set(domains)) or any(not HOSTNAME.fullmatch(domain) for domain in domains):
        raise ValueError("Tailscale direct domains must be non-empty, valid, unique and sorted")
    address_rules = [rule for rule in rules if not rule.startswith("DOMAIN,")]
    validate_output("\n".join(address_rules))
    stun_rules = {line.strip() for line in stun_content.splitlines() if line.lstrip().startswith(("IP-CIDR,", "IP-CIDR6,"))}
    if not stun_rules.issubset(address_rules):
        raise ValueError("Tailscale direct section is missing an address from Tailscale_STUN.list")


def validate_output(content: str) -> None:
    addresses: list[IPAddress] = []
    for raw_line in content.splitlines():
        rule = raw_line.strip()
        if not rule or rule.startswith(("#", ";")):
            continue
        parts = rule.split(",")
        if len(parts) != 3 or parts[0] not in {"IP-CIDR", "IP-CIDR6"} or parts[2] != "no-resolve":
            raise ValueError(f"unsupported generated rule: {rule}")
        network = ipaddress.ip_network(parts[1], strict=True)
        address = network.network_address
        expected_type = "IP-CIDR6" if address.version == 6 else "IP-CIDR"
        if (
            parts[0] != expected_type
            or network.prefixlen != address.max_prefixlen
            or parts[1] != str(network)
            or not address.is_global
            or address.is_multicast
        ):
            raise ValueError(f"expected canonical public host rule: {rule}")
        addresses.append(address)
    if not addresses or addresses != sorted(set(addresses), key=lambda address: (address.version, int(address))):
        raise ValueError("generated addresses must be non-empty, unique and sorted")


def write_atomic(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    file_descriptor, temporary_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    temporary = Path(temporary_name)
    try:
        with os.fdopen(file_descriptor, "w", encoding="utf-8", newline="") as stream:
            stream.write(content)
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


if __name__ == "__main__":
    raise SystemExit(main())
