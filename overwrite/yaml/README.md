<div align="center">

# 🌐 远程 YAML 覆写模块

**按模块变量下载对应 YAML、写入订阅并切换配置**

[模块列表](#-模块列表) · [模块区别](#-模块区别) · [参数说明](#-参数说明) · [订阅链接](#-全部模块订阅链接)

</div>

---

> [!IMPORTANT]
> 模块调用 [`cfg/yaml/`](../../cfg/yaml/) 中的远程 YAML 并写入订阅地址，无需订阅转换后端。DNS、IPv6、TUN、嗅探及其他插件运行参数由 OpenClash LuCI 管理。

## 📦 模块列表

| 功能 | 模块文件 | 调用目标 | 模块变量 |
| --- | --- | --- | --- |
| 标准版 | [`Custom_Clash.conf`](./Custom_Clash.conf) | `Custom_Clash.yaml` | `EN_KEY1`：节点订阅链接 |
| 标准故障转移版 | [`Custom_Clash_Fallback.conf`](./Custom_Clash_Fallback.conf) | `Custom_Clash_Fallback.yaml` | `EN_KEY1`：节点订阅链接 |
| 轻量版 | [`Custom_Clash_Lite.conf`](./Custom_Clash_Lite.conf) | `Custom_Clash_Lite.yaml` | `EN_KEY1`：节点订阅链接 |
| 轻量故障转移版 | [`Custom_Clash_Lite_Fallback.conf`](./Custom_Clash_Lite_Fallback.conf) | `Custom_Clash_Lite_Fallback.yaml` | `EN_KEY1`：节点订阅链接 |
| 极简 GFW 版 | [`Custom_Clash_GFW.conf`](./Custom_Clash_GFW.conf) | `Custom_Clash_GFW.yaml` | `EN_KEY1`：节点订阅链接 |
| 极简 GFW 故障转移版 | [`Custom_Clash_GFW_Fallback.conf`](./Custom_Clash_GFW_Fallback.conf) | `Custom_Clash_GFW_Fallback.yaml` | `EN_KEY1`：节点订阅链接 |
| 重度分流版 | [`Custom_Clash_Full.conf`](./Custom_Clash_Full.conf) | `Custom_Clash_Full.yaml` | `EN_KEY1`：节点订阅链接 |
| 重度分流故障转移版 | [`Custom_Clash_Full_Fallback.conf`](./Custom_Clash_Full_Fallback.conf) | `Custom_Clash_Full_Fallback.yaml` | `EN_KEY1`：节点订阅链接 |
| 8 合 1 | [`Custom_Clash_8in1.conf`](./Custom_Clash_8in1.conf) | 8 个常规 YAML 中任选其一 | `EN_KEY1`：节点订阅；`EN_KEY2`：配置名称 |
| 自建节点 Provider 优先版 | [`Custom_Clash_Selfhosted_Provider_Fallback.conf`](./Custom_Clash_Selfhosted_Provider_Fallback.conf) | `Custom_Clash_Selfhosted_Provider_Fallback.yaml` | `EN_KEY1`：节点订阅；`EN_KEY2`：自建节点订阅 |

### 模块行为

模块从 `cdn.jsdelivr.net` 下载对应的 YAML 到 `/etc/openclash/config/`，将该文件设为当前配置。模块通过 `ruby_map_edit` 把 `EN_KEY` 参数写入相应的 `proxy-providers.*.url`，设置订阅信息 URL，应用配置并触发 OpenClash 重启。模块不会修改仓库中的远程 YAML，也不会将订阅地址上传回本项目。

> [!WARNING]
> 模块每次执行都会覆盖 `/etc/openclash/config/` 下的同名 YAML，文件中的本地修改会丢失。

## 🎯 模块区别

### 单独模块

8 个单独模块的文件名与常规 YAML 一一对应，唯一参数为 `EN_KEY1`。

<a id="8-合-1-模块"></a>

### 8 合 1 模块的版本兼容性

`Custom_Clash_8in1.conf` 可以调用 8 个常规 YAML。通过 `EN_KEY2` 选择版本，留空时默认使用 `Custom_Clash`。

该模块使用 `${EN_KEY2:-Custom_Clash}`，需要 OpenClash 包含 [2026 年 10 月 12 日的变量默认值解析修复](https://github.com/vernesong/OpenClash/commit/fa6fc59bdc2ffb5d0c6093010da509c855028ff7)。正式版 `v0.48.002` 不支持这一语法，会原样保留表达式，无法按预期生成下载地址和配置路径，即使已设置 `EN_KEY2` 也会受到影响。8 个单独模块不依赖该语法。

### 自建节点 Provider 版

`Custom_Clash_Selfhosted_Provider_Fallback.conf` 同时写入节点订阅和自建节点订阅，并调用 `Custom_Clash_Selfhosted_Provider_Fallback.yaml`。

自建节点作为优先出口，订阅节点作为后备。

> [!CAUTION]
> 手动节点版 `Custom_Clash_Selfhosted_Manual_Fallback.yaml` 的协议字段和凭据因节点而异，没有对应的通用覆写模块。

### 模块元信息

支持元信息的 OpenClash 版本会根据模块头部的 `#!NAME`、`#!DESC`、`#!CONFIG`、`#!CRON` 和 `#!ENV` 自动回填新增表单。默认匹配配置为 `all`，模块订阅定时更新为 `off`，环境变量会预填参数名。8 合 1 模块的 `EN_KEY2` 默认值为 `Custom_Clash`。自建节点 Provider 模块的两项订阅地址均为必填项。

元信息只在新增模块时回填，刷新已有模块订阅不会自动修改已保存的参数。`#!ENV` 中的默认值用于填写表单，8 合 1 运行时仍通过 `${EN_KEY2:-Custom_Clash}` 处理未设置或为空的 `EN_KEY2`。`#!CRON = off` 只关闭模块订阅的定时更新，模块执行时仍按 `DOWNLOAD_FILE` 获取 YAML。

## 🔑 参数说明

### 8 个单独模块

`EN_KEY1` 为节点订阅地址，写入 `proxy-providers.provider1.url`。

<a id="8-合-1-模块-1"></a>

### 8 合 1 模块参数

`EN_KEY1` 为节点订阅地址。`EN_KEY2` 为配置名称，取值范围如下。

```text
Custom_Clash
Custom_Clash_Fallback
Custom_Clash_Lite
Custom_Clash_Lite_Fallback
Custom_Clash_GFW
Custom_Clash_GFW_Fallback
Custom_Clash_Full
Custom_Clash_Full_Fallback
```

`EN_KEY2` 留空时默认调用 `Custom_Clash.yaml`。

### 自建节点 Provider 模块

- `EN_KEY1` 写入节点订阅的 `provider1.url`；
- `EN_KEY2` 写入自建节点 `selfhost.url`。

`EN_KEY2` 必须是 Mihomo 可识别且可通过 HTTP 获取的节点订阅或 Provider 文件，单条节点 URI 不受支持。

## 🔐 隐私与更新行为

- 订阅地址通常包含访问凭据，截图、导出配置和分享日志前应脱敏。
- 模块变量保存在本地 OpenClash 环境中；远程模块文件本身不包含订阅地址。
- 模块每次执行都会获取仓库中的当前 YAML，远程更新可能在下次应用或重启时生效。
- 同时启用多个会切换 `CONFIG_FILE` 的模块可能相互覆盖。

## 🔗 全部模块订阅链接

### 标准版

- GitHub Raw 链接：

  ```text
  https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/overwrite/yaml/Custom_Clash.conf
  ```

- jsDelivr 加速链接：

  ```text
  https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/overwrite/yaml/Custom_Clash.conf
  ```

<a id="标准-fallback-版"></a>

### 标准故障转移版

- GitHub Raw 链接：

  ```text
  https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/overwrite/yaml/Custom_Clash_Fallback.conf
  ```

- jsDelivr 加速链接：

  ```text
  https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/overwrite/yaml/Custom_Clash_Fallback.conf
  ```

### 轻量版

- GitHub Raw 链接：

  ```text
  https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/overwrite/yaml/Custom_Clash_Lite.conf
  ```

- jsDelivr 加速链接：

  ```text
  https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/overwrite/yaml/Custom_Clash_Lite.conf
  ```

<a id="轻量-fallback-版"></a>

### 轻量故障转移版

- GitHub Raw 链接：

  ```text
  https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/overwrite/yaml/Custom_Clash_Lite_Fallback.conf
  ```

- jsDelivr 加速链接：

  ```text
  https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/overwrite/yaml/Custom_Clash_Lite_Fallback.conf
  ```

### 极简 GFW 版

- GitHub Raw 链接：

  ```text
  https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/overwrite/yaml/Custom_Clash_GFW.conf
  ```

- jsDelivr 加速链接：

  ```text
  https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/overwrite/yaml/Custom_Clash_GFW.conf
  ```

<a id="极简-gfw-fallback-版"></a>

### 极简 GFW 故障转移版

- GitHub Raw 链接：

  ```text
  https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/overwrite/yaml/Custom_Clash_GFW_Fallback.conf
  ```

- jsDelivr 加速链接：

  ```text
  https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/overwrite/yaml/Custom_Clash_GFW_Fallback.conf
  ```

### 重度分流版

- GitHub Raw 链接：

  ```text
  https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/overwrite/yaml/Custom_Clash_Full.conf
  ```

- jsDelivr 加速链接：

  ```text
  https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/overwrite/yaml/Custom_Clash_Full.conf
  ```

<a id="重度分流-fallback-版"></a>

### 重度分流故障转移版

- GitHub Raw 链接：

  ```text
  https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/overwrite/yaml/Custom_Clash_Full_Fallback.conf
  ```

- jsDelivr 加速链接：

  ```text
  https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/overwrite/yaml/Custom_Clash_Full_Fallback.conf
  ```

### 8 合 1

- GitHub Raw 链接：

  ```text
  https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/overwrite/yaml/Custom_Clash_8in1.conf
  ```

- jsDelivr 加速链接：

  ```text
  https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/overwrite/yaml/Custom_Clash_8in1.conf
  ```

### 自建节点 Provider 优先版

- GitHub Raw 链接：

  ```text
  https://raw.githubusercontent.com/Aethersailor/Custom_OpenClash_Rules/refs/heads/main/overwrite/yaml/Custom_Clash_Selfhosted_Provider_Fallback.conf
  ```

- jsDelivr 加速链接：

  ```text
  https://cdn.jsdelivr.net/gh/Aethersailor/Custom_OpenClash_Rules@main/overwrite/yaml/Custom_Clash_Selfhosted_Provider_Fallback.conf
  ```

## 📚 相关资源

- [`cfg/` 订阅转换模板](../../cfg/)
- [`cfg/yaml/` YAML 配置文件](../../cfg/yaml/)
- [`overwrite/` 其他覆写模块](../)
