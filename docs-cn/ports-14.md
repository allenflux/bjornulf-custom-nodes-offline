# Bjornulf\_custom\_nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [🖼📒 Image Note](#node-131) | `Bjornulf_ImageNote` | 0 / 5 | `STRING` |
| [🖼🔍 Image Details](#node-132) | `Bjornulf_ImageDetails` | 1 / 0 | `INT` · `BOOL` · `STRING` |
| [🖼🔗 Combine Images](#node-133) | `Bjornulf_CombineImages` | 3 / 0 | `IMAGE` |
| [🖼🖼 Merge Images/Videos 📹📹 (Horizontally)](#node-134) | `Bjornulf_MergeImagesHorizontally` | 2 / 2 | `IMAGE` |
| [🖼🖼 Merge Images/Videos 📹📹 (Vertically)](#node-135) | `Bjornulf_MergeImagesVertically` | 2 / 2 | `IMAGE` |
| [🟩➜▢ Green Screen to Transparency](#node-136) | `Bjornulf_GreenScreenToTransparency` | 2 / 0 | `IMAGE` |
| [🦙 Ollama Job Selector 👇](#node-137) | `Bjornulf_OllamaSystemJobSelector` | 1 / 2 | `OLLAMA_JOB` · `STRING` |
| [🦙 Ollama Persona Selector 👇](#node-138) | `Bjornulf_OllamaSystemPersonaSelector` | 1 / 1 | `OLLAMA_PERSONA` · `STRING` |
| [🦙👁 Ollama Vision](#node-139) | `Bjornulf_OllamaImageVision` | 5 / 2 | `STRING` |
| [🦙👁 Ollama Vision Prompt Selector](#node-140) | `Bjornulf_OllamaVisionPromptSelector` | 1 / 2 | `STRING` |

<a name="node-131"></a>

### 🖼📒 Image Note

工作流标识 `Bjornulf_ImageNote`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Image Note"]
    B["images · IMAGE<br/>image_path · STRING<br/>note · STRING<br/>note_2 · STRING<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["image_path · STRING<br/>note · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `images` | `IMAGE` | 图像批次 |
| 可选 | `image_path` | `STRING` | 文本 |
| 可选 | `note` | `STRING` | 文本 |
| 可选 | `note_2` | `STRING` | 文本 |
| 可选 | `note_3` | `STRING` | 文本 |
| 输出 1 | `image_path` | `STRING` | 文本 |
| 输出 2 | `note` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-132"></a>

### 🖼🔍 Image Details

工作流标识 `Bjornulf_ImageDetails`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Image Details"]
    A["image_input · IMAGE"] -->|必填| N
    N -->|输出| Z["WIDTH · INT<br/>HEIGHT · INT<br/>HAS_TRANSPARENCY · BOOL<br/>ORIENTATION · STRING<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_input` | `IMAGE` | 图像批次 |
| 输出 1 | `WIDTH` | `INT` | 整数 |
| 输出 2 | `HEIGHT` | `INT` | 整数 |
| 输出 3 | `HAS_TRANSPARENCY` | `BOOL` | — |
| 输出 4 | `ORIENTATION` | `STRING` | 文本 |
| 输出 5 | `TYPE` | `STRING` | 文本 |
| 输出 6 | `ALL` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-133"></a>

### 🖼🔗 Combine Images

工作流标识 `Bjornulf_CombineImages`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Combine Images"]
    A["number_of_images · INT<br/>all_in_one · BOOLEAN<br/>image_1 · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_images` | `INT` | 1 ～ 50 |
| 必填 | `all_in_one` | `BOOLEAN` | 布尔值 |
| 必填 | `image_1` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-134"></a>

### 🖼🖼 Merge Images/Videos 📹📹 (Horizontally)

工作流标识 `Bjornulf_MergeImagesHorizontally`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Merge Images/Videos    (Horizontally)"]
    A["image1 · IMAGE<br/>image2 · IMAGE"] -->|必填| N
    B["image3 · IMAGE<br/>image4 · IMAGE"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image1` | `IMAGE` | 图像批次 |
| 必填 | `image2` | `IMAGE` | 图像批次 |
| 可选 | `image3` | `IMAGE` | 图像批次 |
| 可选 | `image4` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-135"></a>

### 🖼🖼 Merge Images/Videos 📹📹 (Vertically)

工作流标识 `Bjornulf_MergeImagesVertically`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Merge Images/Videos    (Vertically)"]
    A["image1 · IMAGE<br/>image2 · IMAGE"] -->|必填| N
    B["image3 · IMAGE<br/>image4 · IMAGE"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image1` | `IMAGE` | 图像批次 |
| 必填 | `image2` | `IMAGE` | 图像批次 |
| 可选 | `image3` | `IMAGE` | 图像批次 |
| 可选 | `image4` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-136"></a>

### 🟩➜▢ Green Screen to Transparency

工作流标识 `Bjornulf_GreenScreenToTransparency`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Green Screen to Transparency"]
    A["image · IMAGE<br/>threshold · FLOAT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-137"></a>

### 🦙 Ollama Job Selector 👇

工作流标识 `Bjornulf_OllamaSystemJobSelector`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Ollama Job Selector"]
    A["selected_prompt · COMBO"] -->|必填| N
    B["OLLAMA_PERSONA<br/>custom_prompt_prefix · STRING"] -->|可选| N
    N -->|输出| Z["OLLAMA_JOB<br/>prompt_text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `selected_prompt` | `COMBO` | 下拉选项 |
| 可选 | `OLLAMA_PERSONA` | `OLLAMA_PERSONA` | 接线输入 |
| 可选 | `custom_prompt_prefix` | `STRING` | 文本 |
| 输出 1 | `OLLAMA_JOB` | `OLLAMA_JOB` | — |
| 输出 2 | `prompt_text` | `STRING` | 文本 |

<a name="node-138"></a>

### 🦙 Ollama Persona Selector 👇

工作流标识 `Bjornulf_OllamaSystemPersonaSelector`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Ollama Persona Selector"]
    A["selected_prompt · COMBO"] -->|必填| N
    B["custom_prompt_prefix · STRING"] -->|可选| N
    N -->|输出| Z["OLLAMA_PERSONA<br/>prompt_text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `selected_prompt` | `COMBO` | 下拉选项 |
| 可选 | `custom_prompt_prefix` | `STRING` | 文本 |
| 输出 1 | `OLLAMA_PERSONA` | `OLLAMA_PERSONA` | — |
| 输出 2 | `prompt_text` | `STRING` | 文本 |

<a name="node-139"></a>

### 🦙👁 Ollama Vision

工作流标识 `Bjornulf_OllamaImageVision`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Ollama Vision"]
    A["IMAGE<br/>OLLAMA_VISION_PROMPT · STRING<br/>vram_retention_minutes · INT<br/>seed · INT<br/>另有 1 项"] -->|必填| N
    B["OLLAMA_CONFIG<br/>context · STRING"] -->|可选| N
    N -->|输出| Z["response · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `IMAGE` | `IMAGE` | 图像批次 |
| 必填 | `OLLAMA_VISION_PROMPT` | `STRING` | 接线输入 |
| 必填 | `vram_retention_minutes` | `INT` | 0 ～ 99 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `answer_single_line` | `BOOLEAN` | 布尔值 |
| 可选 | `OLLAMA_CONFIG` | `OLLAMA_CONFIG` | 接线输入 |
| 可选 | `context` | `STRING` | 文本 |
| 输出 1 | `response` | `STRING` | 文本 |

<a name="node-140"></a>

### 🦙👁 Ollama Vision Prompt Selector

工作流标识 `Bjornulf_OllamaVisionPromptSelector`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Ollama Vision Prompt Selector"]
    A["prompt_type · COMBO"] -->|必填| N
    B["prefix_custom_prompt · STRING<br/>suffix_custom_prompt · STRING"] -->|可选| N
    N -->|输出| Z["OLLAMA_VISION_PROMPT · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt_type` | `COMBO` | 下拉选项 |
| 可选 | `prefix_custom_prompt` | `STRING` | 文本 |
| 可选 | `suffix_custom_prompt` | `STRING` | 文本 |
| 输出 1 | `OLLAMA_VISION_PROMPT` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)
