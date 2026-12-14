# Bjornulf\_custom\_nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [🦙💬 Ollama Talk](#node-141) | `Bjornulf_OllamaTalk` | 7 / 3 | `STRING` |
| [🧑📝 Character Description Generator](#node-142) | `Bjornulf_CharacterDescriptionGenerator` | 1 / 0 | `STRING` |
| [🧹 Free VRAM hack](#node-143) | `Bjornulf_FreeVRAM` | 1 / 0 | `*` |
| [🩷 Empty Latent Selector](#node-144) | `Bjornulf_LatentResolutionSelector` | 2 / 0 | `LATENT` |
| [📝➜🔊 Kokoro - Text to Speech](#node-145) | `Bjornulf_KokoroTTS` | 8 / 1 | `AUDIO` · `STRING` · `FLOAT` |
| [☁🎨 API Image Generator (CivitAI) 🎨☁](#node-146) | `Bjornulf_APIGenerateCivitAI` | 10 / 5 | `IMAGE` · `STRING` |
| [☁👑 Add Lora (API ONLY - CivitAI) 👑☁](#node-147) | `Bjornulf_APIGenerateCivitAIAddLORA` | 2 / 1 | `add_LORA` |
| [📥🕑🤖 Load CivitAI Links](#node-148) | `Bjornulf_LoadCivitAILinks` | 4 / 1 | `IMAGE` · `STRING` |
| [📌🅰️ Set Variable from Text](#node-149) | `Bjornulf_TextToVariable` | 2 / 0 | `STRING` |
| [📥🖼 Load Image Base64 (Transparency)](#node-150) | `Bjornulf_loadImageBase64Transparency` | 1 / 0 | `IMAGE` · `MASK` |

<a name="node-141"></a>

### 🦙💬 Ollama Talk

工作流标识 `Bjornulf_OllamaTalk`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Ollama Talk"]
    A["user_prompt · STRING<br/>seed · INT<br/>max_tokens · INT<br/>vram_retention_minutes · INT<br/>另有 3 项"] -->|必填| N
    B["OLLAMA_CONFIG<br/>context · STRING<br/>OLLAMA_JOB"] -->|可选| N
    N -->|输出| Z["ollama_response · STRING<br/>updated_context · STRING<br/>system_prompt · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `user_prompt` | `STRING` | 文本 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `max_tokens` | `INT` | 1 ～ 4096 |
| 必填 | `vram_retention_minutes` | `INT` | 0 ～ 99 |
| 必填 | `answer_single_line` | `BOOLEAN` | 布尔值 |
| 必填 | `waiting_for_prompt` | `BOOLEAN` | 布尔值 |
| 必填 | `use_context_file` | `BOOLEAN` | 布尔值 |
| 可选 | `OLLAMA_CONFIG` | `OLLAMA_CONFIG` | 接线输入 |
| 可选 | `context` | `STRING` | 接线输入 |
| 可选 | `OLLAMA_JOB` | `OLLAMA_JOB` | 接线输入 |
| 输出 1 | `ollama_response` | `STRING` | 文本 |
| 输出 2 | `updated_context` | `STRING` | 文本 |
| 输出 3 | `system_prompt` | `STRING` | 文本 |

<a name="node-142"></a>

### 🧑📝 Character Description Generator

工作流标识 `Bjornulf_CharacterDescriptionGenerator`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Character Description Generator"]
    A["character_file · COMBO"] -->|必填| N
    N -->|输出| Z["sentences · STRING<br/>words · STRING<br/>name · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `character_file` | `COMBO` | 下拉选项 |
| 输出 1 | `sentences` | `STRING` | 文本 |
| 输出 2 | `words` | `STRING` | 文本 |
| 输出 3 | `name` | `STRING` | 文本 |

<a name="node-143"></a>

### 🧹 Free VRAM hack

工作流标识 `Bjornulf_FreeVRAM`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Free VRAM hack"]
    A["anything · *"] -->|必填| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anything` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-144"></a>

### 🩷 Empty Latent Selector

工作流标识 `Bjornulf_LatentResolutionSelector`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Empty Latent Selector"]
    A["resolution_preset · COMBO<br/>batch_size · INT"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `resolution_preset` | `COMBO` | 下拉选项 |
| 必填 | `batch_size` | `INT` | 1 ～ 64 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-145"></a>

### 📝➜🔊 Kokoro - Text to Speech

工作流标识 `Bjornulf_KokoroTTS`　·　菜单 `Bjornulf/Kokoro`

```mermaid
flowchart LR
    N["Kokoro - Text to Speech"]
    A["text · STRING<br/>voice · COMBO<br/>language · COMBO<br/>speed · FLOAT<br/>另有 4 项"] -->|必填| N
    B["connect_to_workflow · *"] -->|可选| N
    N -->|输出| Z["AUDIO<br/>audio_path · STRING<br/>audio_full_path · STRING<br/>audio_duration · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `voice` | `COMBO` | 下拉选项 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 必填 | `speed` | `FLOAT` | 0.5 ～ 2.0 |
| 必填 | `autoplay` | `BOOLEAN` | 布尔值 |
| 必填 | `save_audio` | `BOOLEAN` | 布尔值 |
| 必填 | `overwrite` | `BOOLEAN` | 布尔值 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `connect_to_workflow` | `*` | 接线输入 |
| 输出 1 | `AUDIO` | `AUDIO` | 音频 |
| 输出 2 | `audio_path` | `STRING` | 文本 |
| 输出 3 | `audio_full_path` | `STRING` | 文本 |
| 输出 4 | `audio_duration` | `FLOAT` | 浮点数 |

<a name="node-146"></a>

### ☁🎨 API Image Generator (CivitAI) 🎨☁

工作流标识 `Bjornulf_APIGenerateCivitAI`　·　菜单 `Civitai`

```mermaid
flowchart LR
    N["API Image Generator (CivitAI)"]
    A["api_token · STRING<br/>prompt · STRING<br/>negative_prompt · STRING<br/>width · INT<br/>另有 6 项"] -->|必填| N
    B["model_urn · STRING<br/>add_LORA · STRING<br/>DO_NOT_WAIT · BOOLEAN<br/>links_file · STRING<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["images · IMAGE<br/>generation_info · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_token` | `STRING` | 文本 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `negative_prompt` | `STRING` | 文本 |
| 必填 | `width` | `INT` | 128 ～ 1024 |
| 必填 | `height` | `INT` | 128 ～ 1024 |
| 必填 | `steps` | `INT` | 1 ～ 50 |
| 必填 | `cfg_scale` | `FLOAT` | 1.0 ～ 30.0 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `number_of_images` | `INT` | 1 ～ 10 |
| 必填 | `timeout` | `INT` | 60 ～ 1800 |
| 可选 | `model_urn` | `STRING` | 文本 |
| 可选 | `add_LORA` | `STRING` | 文本 |
| 可选 | `DO_NOT_WAIT` | `BOOLEAN` | 布尔值 |
| 可选 | `links_file` | `STRING` | 文本 |
| 可选 | `LIST_from_style_selector` | `STRING` | 文本 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `generation_info` | `STRING` | 文本 |

<a name="node-147"></a>

### ☁👑 Add Lora (API ONLY - CivitAI) 👑☁

工作流标识 `Bjornulf_APIGenerateCivitAIAddLORA`　·　菜单 `Civitai`

```mermaid
flowchart LR
    N["Add Lora (API ONLY - CivitAI)"]
    A["lora_urn · STRING<br/>strength · FLOAT"] -->|必填| N
    B["add_LORA"] -->|可选| N
    N -->|输出| Z["add_LORA"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_urn` | `STRING` | 文本 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 2.0 |
| 可选 | `add_LORA` | `add_LORA` | 接线输入 |
| 输出 1 | `add_LORA` | `add_LORA` | — |

<a name="node-148"></a>

### 📥🕑🤖 Load CivitAI Links

工作流标识 `Bjornulf_LoadCivitAILinks`　·　菜单 `Civitai`

```mermaid
flowchart LR
    N["Load CivitAI Links"]
    A["api_token · STRING<br/>links_file_path · STRING<br/>selected_file · COMBO<br/>direct_links · STRING"] -->|必填| N
    B["auto_save · BOOLEAN"] -->|可选| N
    N -->|输出| Z["images · IMAGE<br/>status_info · STRING<br/>LIST_style · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_token` | `STRING` | 文本 |
| 必填 | `links_file_path` | `STRING` | 文本 |
| 必填 | `selected_file` | `COMBO` | 下拉选项 |
| 必填 | `direct_links` | `STRING` | 文本 |
| 可选 | `auto_save` | `BOOLEAN` | 布尔值 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `status_info` | `STRING` | 文本 |
| 输出 3 | `LIST_style` | `STRING` | 列表 |

<a name="node-149"></a>

### 📌🅰️ Set Variable from Text

工作流标识 `Bjornulf_TextToVariable`　·　菜单 `Custom`

```mermaid
flowchart LR
    N["Set Variable from Text"]
    A["variable_name · STRING<br/>text_value · STRING"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `variable_name` | `STRING` | 文本 |
| 必填 | `text_value` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-150"></a>

### 📥🖼 Load Image Base64 (Transparency)

工作流标识 `Bjornulf_loadImageBase64Transparency`　·　菜单 `EasyUse/Image/LoadImage`

```mermaid
flowchart LR
    N["Load Image Base64 (Transparency)"]
    A["base64_data · STRING"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base64_data` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)
