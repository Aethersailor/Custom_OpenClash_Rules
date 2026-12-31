<div align="center">

# 🧩 OpenClash 订阅转换模板

**OpenClash `dev` 版内置的 8 个模板，以及 1 个兼容文件**

[模板列表](#-模板列表) · [版本区别](#-版本区别) · [Stash 模板](#-stash-模板) · [其他配置文件](#-其他配置文件) · [备用链接](#-备用远程链接)

</div>

---

> [!IMPORTANT]
> 本目录直接存放 `.ini` 订阅转换模板。OpenClash `dev` 版当前已内置全部 8 个模板，包括标准版、轻量版、极简 GFW 版、重度分流版，以及文件名以 `_Fallback` 结尾的对应故障转移版。

内置状态可在 OpenClash 上游 `dev` 分支的 [`sub_ini.list`](https://github.com/vernesong/OpenClash/blob/dev/luci-app-openclash/root/usr/share/openclash/res/sub_ini.list) 中核对。不同 OpenClash 分支或版本的内置列表可能不同。

OpenClash `dev` 分支的内置列表已收录本仓库全部 8 个模板的远程地址，模板内容仍由本项目维护。仓库更新后，后续订阅转换会获取对应分支上的当前模板。

> [!NOTE]
> `.ini` 文件是订阅转换模板，不能直接作为 OpenClash 运行配置上传。

订阅转换会将订阅地址和转换参数发送给所选后端。公共后端的稳定性、兼容性和隐私不由本项目控制。

## 📁 模板列表

本目录包含 4 个普通版及对应的 4 个故障转移版，共 8 个模板：

| 版本 | 文件 | 定位 |
| --- | --- | --- |
| 标准版 | [`Custom_Clash.ini`](./Custom_Clash.ini) | 日常分流与复杂度均衡，建议多数用户优先选择 |
| 标准故障转移版 | [`Custom_Clash_Fallback.ini`](./Custom_Clash_Fallback.ini) | 标准版分流结构，主要业务组自动故障转移 |
| 轻量版 | [`Custom_Clash_Lite.ini`](./Custom_Clash_Lite.ini) | 策略组较少，结构简洁，维护成本较低 |
| 轻量故障转移版 | [`Custom_Clash_Lite_Fallback.ini`](./Custom_Clash_Lite_Fallback.ini) | 轻量结构与自动故障转移结合 |
| 极简 GFW 版 | [`Custom_Clash_GFW.ini`](./Custom_Clash_GFW.ini) | 主要处理 GFW 相关流量，其余流量默认直连 |
| 极简 GFW 故障转移版 | [`Custom_Clash_GFW_Fallback.ini`](./Custom_Clash_GFW_Fallback.ini) | 极简分流与自动故障转移结合 |
| 重度分流版 | [`Custom_Clash_Full.ini`](./Custom_Clash_Full.ini) | 业务、地区和节点用途分组更丰富 |
| 重度分流故障转移版 | [`Custom_Clash_Full_Fallback.ini`](./Custom_Clash_Full_Fallback.ini) | 重度分流结构与自动故障转移结合 |

[`Custom_Clash_Mainland.ini`](./Custom_Clash_Mainland.ini) 是由统一兼容配置生成流程从 `Custom_Clash.ini` 自动同步的文件，不是独立配置版本。不要直接修改该文件。

## 📊 版本区别

| 系列 | 特点 | 建议 |
| --- | --- | --- |
| **标准版** | 常用业务覆盖与复杂度均衡 | 不确定时优先选择 |
| **轻量版** | 策略组更少，结构更简洁 | 重视低维护成本 |
| **极简 GFW 版** | 主要代理 GFW 相关流量 | 只需要基础分流 |
| **重度分流版** | 业务、地区和节点用途分类最多 | 节点丰富并需要精细选路 |

<a id="普通版与-fallback-版"></a>

### 普通版与故障转移版

- **普通版：** 主要业务策略组使用 `select`，便于手动选择出口。
- **故障转移版：** 主要业务策略组使用 `fallback`，按候选顺序检测并自动切换。

> [!WARNING]
> `fallback` 只判断健康检查地址是否可达，不能判断节点是否具备流媒体、AI 服务或特定地区的解锁能力。
>
> 订阅缺少某个地区的节点时，部分后端会用 `DIRECT` 填充空组，导致原本应走代理的流量直连。模板中明确列出的「全球直连」仍可用。

## 📲 Stash 模板

Stash 专用订阅转换模板仓库 [`Aethersailor/Custom_Stash_Rules`](https://github.com/Aethersailor/Custom_Stash_Rules) 已归档。本项目已停止生成和同步 Stash 模板，本目录仅维护 OpenClash 模板。历史 Stash 模板不再跟随本项目的规则和策略更新。

## 🧭 其他配置文件

| 类型 | 目录 |
| --- | --- |
| 远程 YAML 覆写模块 | [`../overwrite/yaml/`](../overwrite/yaml/) |
| YAML 配置文件 | [`yaml/`](./yaml/) |

订阅转换模板、远程 YAML 覆写模块和 YAML 配置文件采用同一套配置设计。同一版本的策略组定位、规则顺序和分流逻辑应保持一致，实际结果还会受到订阅转换后端及 OpenClash 版本影响。

## 🔗 备用远程链接

以下地址适用于旧版 OpenClash、自建订阅转换后端和其他兼容工具。

<details>
<summary><strong>展开查看全部 8 个模板的备用地址</strong></summary>

<br>

### 标准版

加速地址（`cdn.jsdelivr.net`）：

```text
https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/cfg/Custom_Clash.ini
```

GitHub Raw 地址：

```text
https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/cfg/Custom_Clash.ini
```

<a id="标准-fallback-版"></a>

### 标准故障转移版

加速地址（`cdn.jsdelivr.net`）：

```text
https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/cfg/Custom_Clash_Fallback.ini
```

GitHub Raw 地址：

```text
https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/cfg/Custom_Clash_Fallback.ini
```

### 轻量版

加速地址（`cdn.jsdelivr.net`）：

```text
https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/cfg/Custom_Clash_Lite.ini
```

GitHub Raw 地址：

```text
https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/cfg/Custom_Clash_Lite.ini
```

<a id="轻量-fallback-版"></a>

### 轻量故障转移版

加速地址（`cdn.jsdelivr.net`）：

```text
https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/cfg/Custom_Clash_Lite_Fallback.ini
```

GitHub Raw 地址：

```text
https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/cfg/Custom_Clash_Lite_Fallback.ini
```

### 极简 GFW 版

加速地址（`cdn.jsdelivr.net`）：

```text
https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/cfg/Custom_Clash_GFW.ini
```

GitHub Raw 地址：

```text
https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/cfg/Custom_Clash_GFW.ini
```

<a id="极简-gfw-fallback-版"></a>

### 极简 GFW 故障转移版

加速地址（`cdn.jsdelivr.net`）：

```text
https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/cfg/Custom_Clash_GFW_Fallback.ini
```

GitHub Raw 地址：

```text
https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/cfg/Custom_Clash_GFW_Fallback.ini
```

### 重度分流版

加速地址（`cdn.jsdelivr.net`）：

```text
https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/cfg/Custom_Clash_Full.ini
```

GitHub Raw 地址：

```text
https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/cfg/Custom_Clash_Full.ini
```

<a id="重度分流-fallback-版"></a>

### 重度分流故障转移版

加速地址（`cdn.jsdelivr.net`）：

```text
https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/cfg/Custom_Clash_Full_Fallback.ini
```

GitHub Raw 地址：

```text
https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/cfg/Custom_Clash_Full_Fallback.ini
```

</details>

---

<div align="center">

请以仓库 `main` 分支中的最新文件为准。

</div>
