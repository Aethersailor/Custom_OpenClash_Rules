<div align="center">

# 📄 OpenClash 最小 YAML 配置

**8 个常规配置、2 个自建节点优先配置，以及 1 个完整参考模板**

[文件列表](#file-list) · [普通版与故障转移版](#standard-vs-fallback) · [自建节点配置](#selfhosted-fallback) · [远程覆写模块](#-远程覆写模块)

</div>

---

> [!IMPORTANT]
> 本目录中的正式 YAML 是 **OpenClash 专用最小配置：** 主要定义节点来源、静态节点、策略组、Rule Provider 和分流规则。端口、运行模式、DNS、IPv6、TUN、嗅探、GeoData、日志及控制器等参数由 OpenClash LuCI 管理。

`proxy-providers.provider1.url` 中的 `"url"` 是订阅地址占位符。本地副本不会自动合并仓库的后续更新。

> [!WARNING]
> 订阅 URL、自建节点 UUID、密钥及其他认证信息属于敏感数据，含有这些信息的 YAML 不宜公开。

<a id="file-list"></a>

## 📁 文件列表

### 8 个常规 YAML

| 版本 | YAML 文件 | 对应 `.ini` | 定位 |
| --- | --- | --- | --- |
| 标准版 | [`Custom_Clash.yaml`](./Custom_Clash.yaml) | `Custom_Clash.ini` | 均衡，适合多数用户 |
| 标准故障转移版 | [`Custom_Clash_Fallback.yaml`](./Custom_Clash_Fallback.yaml) | `Custom_Clash_Fallback.ini` | 自动按候选顺序故障转移 |
| 轻量版 | [`Custom_Clash_Lite.yaml`](./Custom_Clash_Lite.yaml) | `Custom_Clash_Lite.ini` | 策略组更少，维护更简单 |
| 轻量故障转移版 | [`Custom_Clash_Lite_Fallback.yaml`](./Custom_Clash_Lite_Fallback.yaml) | `Custom_Clash_Lite_Fallback.ini` | 轻量结构与故障转移结合 |
| 极简 GFW 版 | [`Custom_Clash_GFW.yaml`](./Custom_Clash_GFW.yaml) | `Custom_Clash_GFW.ini` | 只保留基础代理与直连逻辑 |
| 极简 GFW 故障转移版 | [`Custom_Clash_GFW_Fallback.yaml`](./Custom_Clash_GFW_Fallback.yaml) | `Custom_Clash_GFW_Fallback.ini` | 极简结构与故障转移结合 |
| 重度分流版 | [`Custom_Clash_Full.yaml`](./Custom_Clash_Full.yaml) | `Custom_Clash_Full.ini` | 业务和地区分组最丰富 |
| 重度分流故障转移版 | [`Custom_Clash_Full_Fallback.yaml`](./Custom_Clash_Full_Fallback.yaml) | `Custom_Clash_Full_Fallback.ini` | 重度分流结构与故障转移结合 |

这 8 个文件与对应 `.ini` 在策略组、规则顺序、节点分组，以及普通版与故障转移版的使用方式上尽量保持一致，但实现方式不同。

<a id="2-个自建节点--机场后备-yaml"></a>

### 2 个自建节点优先、订阅节点后备的 YAML 配置

| 文件 | 自建节点来源 | 适用情况 |
| --- | --- | --- |
| [`Custom_Clash_Selfhosted_Manual_Fallback.yaml`](./Custom_Clash_Selfhosted_Manual_Fallback.yaml) | 顶层 `proxies` 中的静态节点 | 熟悉节点协议参数，希望直接维护节点配置 |
| [`Custom_Clash_Selfhosted_Provider_Fallback.yaml`](./Custom_Clash_Selfhosted_Provider_Fallback.yaml) | 独立 `selfhost` HTTP Proxy Provider | 已有可通过 HTTP 获取的自建节点订阅或 Provider 文件 |

两者均以自建节点作为优先出口、订阅节点 `provider1` 作为后备，并基于标准故障转移版的策略组与规则扩展。

### 完整参考模板

[`Complete_YAML_Configuration_Template.yaml`](./Complete_YAML_Configuration_Template.yaml) 包含端口、DNS、TUN、嗅探、GeoData 等运行参数，展示完整的 Mihomo YAML 配置结构。

> [!CAUTION]
> 该文件仅供参考，包含正式 YAML 交由 OpenClash LuCI 管理的运行参数。

## 📊 常规版本区别

| 版本 | 特点 | 建议 |
| --- | --- | --- |
| 标准版 | 日常业务覆盖与复杂度均衡 | 不确定时优先选择 |
| 轻量版 | 策略组较少，结构简洁 | 不需要复杂流媒体和业务分流 |
| 极简 GFW 版 | 主要代理受阻流量，其余直连 | 只需要基础代理 |
| 重度分流版 | 业务、地区和节点用途分类最多 | 节点丰富、需要精确选路 |

<a id="standard-vs-fallback"></a>

<a id="-普通版与-fallback-版"></a>

## 🔁 普通版与故障转移版

- **普通版：** 主要业务策略组使用 `select`，便于手动决定出口。
- **故障转移版：** 主要业务策略组使用 `fallback`，按候选顺序自动检测和切换。

> [!WARNING]
> `fallback` 只验证健康检查地址的连通性，不能判断流媒体、AI 或其他服务的地区解锁能力。

地区组没有匹配节点时，支持 `empty-fallback` 的 Mihomo 会拒绝通过该空组的连接，避免意外直连。明确列出「全球直连」的策略组仍可使用直连。

故障转移组按列出的顺序选择可用出口。标准版、轻量版、重度版和自建版本中，不含直连选项的故障转移组在地区组和「自动选择」之后保留订阅节点，供启动时地区组尚未完成检测或检测失败时使用。

<a id="selfhosted-fallback"></a>

<a id="‍️-自建节点--机场后备"></a>

## 🏴‍☠️ 自建节点优先、订阅节点后备

两个自建版本中的 Steam 默认跟随「故障转移」，自建节点不可用时可切换至订阅节点。仍可在 Steam 组手动指定出口。已匹配下载直连规则的流量不经过该组。

<a id="手工节点版"></a>

### 手动节点版

`Custom_Clash_Selfhosted_Manual_Fallback.yaml` 预留 VLESS + REALITY + Vision 节点。`server`、`port`、`uuid`、`servername`、`public-key` 和 `short-id` 的值取决于服务端配置。节点的 `name` 必须与「🏴‍☠️ 自建节点」组中 `proxies` 引用的名称一致。

该版本没有对应的通用远程覆写模块，因为不同节点协议和字段差异较大，且敏感参数不适合通过一组通用变量统一映射。

### Provider 版

`Custom_Clash_Selfhosted_Provider_Fallback.yaml` 包含：

- `provider1`：节点订阅；
- `selfhost`：自建节点订阅；
- `🏴‍☠️ 自建节点`：从 `selfhost` 中选择可用节点；
- `fallback` 类型的代理策略组：自建节点优先，订阅节点地区组后备。

`selfhost.url` 必须是 Mihomo 可识别且可通过 HTTP 获取的节点来源，例如：

- 以 `proxies:` 开头的 Mihomo Provider YAML；
- 逐行节点 URI 订阅；
- 上述 URI 订阅的 Base64 编码内容。

单条 `vless://`、`hysteria2://` 或 `tuic://` 链接不能用作 HTTP Provider 地址。使用公共转换服务会暴露完整节点凭据。

## 🌐 远程覆写模块

[`overwrite/yaml/`](../../overwrite/yaml/) 中有 10 个远程模块。

- 8 个单独模块：固定调用对应常规 YAML；
- 1 个 8 合 1 模块：通过 `EN_KEY2` 选择 8 个常规 YAML；
- 1 个自建节点 Provider 模块：支持节点订阅和自建节点订阅。

远程模块会下载对应 YAML，并将模块变量写入 Provider URL。它不会替代 LuCI 设置，也不会为手动自建节点版自动生成协议参数。

## 📚 相关资源

- [`cfg/` 订阅转换模板](../)
- [`overwrite/yaml/` 远程 YAML 覆写模块](../../overwrite/yaml/)
