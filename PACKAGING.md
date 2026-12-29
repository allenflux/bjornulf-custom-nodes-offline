# bjornulf-custom-nodes-offline 1.1.15

在线模型下载开关保持不变。第三方镜像可匿名下载，只有服务商的 HTTPS 接口接收对应密钥。跨来源跳转不转发认证头。角色文件选择框按文件名稳定排序，文件集合和本次对照的首项不变。Flux 的 API 密钥默认为空。

## 历史记录

# bjornulf-custom-nodes-offline 1.1.13

基于 1.1.12 版本的离线包，源包 SHA-256 为 `313223eeb80f3c8fbec7fb4d87ffde47698e4127a4dc8a31d34f6a5b34f136cd`。保留节点 ID、工作流参数、依赖与许可证。使用 Linux x86_64、CPython 3.12 和 ComfyUI 0.48.1，安装选项 `--mode local --no-deps --exit-on-fail`。

## 内存预检

按类型提升和输出缓冲区宽度估算 cat 和 stack，按填充值推断 full 的默认类型。repeat_interleave 按实际重复总量和每项元素数计算。沿用原来 64 MiB 的预检门槛和 ComfyUI 的内存检查接口。预检针对输出张量，不涵盖所有算子的内部临时空间。

补丁在 2.5 GiB 无网络 CPU 容器通过类型、输出尺寸、拒绝与恢复回归。每个适用模块覆盖 9 个生产阈值边界，超预算场景用拦截后端验证。GPU 异步路径只做接口检查。最终 ZIP 的 SHA-256、单包断网启动、注册核验与签名状态见按版本配套的外部发布记录。未单独承诺所有业务模型推理均通过。

## 上一版打包记录

# bjornulf-custom-nodes-offline 1.1.12

本版本适用于 Linux x86_64、CPython 3.12、ComfyUI 0.48.1。使用 `--mode local --no-deps --exit-on-fail`，解压到独立节点目录。

本版保留 162 项原有图节点 ID。独立断网启动、节点定义和摘要以实际发布的运行报告为准。启动验证不涵盖所有模型或外部服务。授权说明和基线摘要见 DISTRIBUTION.md。请保留各组件的许可。

## 基线打包记录

# Packaging & Hardening Summary — `bjornulf-custom-nodes-offline`

| Field | Value |
| --- | --- |
| Package Name | `bjornulf-custom-nodes-offline` |
| Version | `1.1.10` |
| PublisherId | `allenflux` |
| Upstream Source | `https://github.com/justUmen/Bjornulf_custom_nodes` (`unknown`) |
| Python Files Modified | `23` / `129` |
| OOM Preflight Call Sites Guarded | `38` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `2` |
| Runtime `pip` Calls Neutralized | `0` |
| `torch.cuda.empty_cache()` Guarded | `4` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `all local / no remote runtime assets` |
| Built-in Offline Fallbacks | `none required` |
| Non-Runtime Bloat / Cache Files Stripped | `1` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |

## 本轮复核（2026-12-12）

- Hugging Face 本地模型缺失时提示配置路径、文件、缓存与修复步骤，保留原异常类型。
- ZIP 候选版本为 `1.1.10`。此候选包尚缺目标镜像生成的节点清单。完整工作流、GPU 和 OOM 验收等待实测。

## Security Hardening (1.1.14, 2026-12-26)

- Hardened `audio_preview.py` (blocked arbitrary local file copy to `temp/Bjornulf`, replaced `urllib.request.urlretrieve` with SSRF-guarded bounded download 128 MiB / 90s).
- Added strict connect/read/wall-clock timeouts, polling deadline (300s), and download size limits across `API_civitai.py`, `text_to_speech.py`, `text_to_speech_kokoro.py`, `API_falAI.py`, `API_flux.py`, `API_StableDiffusion.py`, `API_openai.py`, `openai_nodes.py`, `free_vram_hack.py`, and `save_bjornulf_lobechat.py`.
