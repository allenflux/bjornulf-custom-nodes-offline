# Bjornulf Custom Nodes

简体中文 · [English](README.en.md)

## 简介

把提示词处理、LoRA 选择、蒙版和音视频工具放进同一套工作流。

**主要功能**

- 分别扩展和柔化矩形蒙版的四条边
- 从多个区域中保留面积最大的蒙版
- 提供提示词编辑、LoRA 选择与音频预览工具

<a name="catalog"></a>

[查看全部 162 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>逐边柔化矩形蒙版</summary>

用矩形圈住蒙版区域，再分别调整四条边的扩展距离和柔化程度。工具集还可整理提示词、选择 LoRA，调用外部生成服务需配置相应接口。

相关节点　[👺➜▢ Convert mask to rectangle (with Blur)](docs-cn/ports-07.md#node-61)

![逐边柔化矩形蒙版](docs-cn/art/workflow.svg)

![👺➜▢ Convert mask to rectangle (with Blur) 接线图](docs-cn/art/node-061.svg)

</details>

<details>
<summary>保留空行的行号</summary>

给 `one` 和 `third line` 之间留一行空白，编号时将空行也计入。

示例节点　[🔢 Add line numbers](docs-cn/ports-12.md#node-118)

![保留空行的行号](docs-cn/art/node-118.svg)

</details>

## ComfyUI 工作流

[保留空行的行号 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/137-numbered-lines.json)

预览文本应包含 `3 | third line`。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install bjornulf-custom-nodes-offline@1.1.13 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `👺➜▢ Convert mask to rectangle (with Blur)`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# bjornulf-custom-nodes-offline

Offline-ready, memory-guarded repackaging of [Bjornulf_custom_nodes](https://github.com/justUmen/Bjornulf_custom_nodes) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`38` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `2` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `4` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
