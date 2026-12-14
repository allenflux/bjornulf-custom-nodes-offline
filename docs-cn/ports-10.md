# Bjornulf\_custom\_nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [📥 Load Text From Path](#node-91) | `Bjornulf_LoadTextFromPath` | 1 / 0 | `STRING` |
| [📥🅰️ Load Global Variables](#node-92) | `Bjornulf_LoadGlobalVariables` | 1 / 3 | `STRING` |
| [📥👑 Load Lora Pony (+Download from CivitAi)](#node-93) | `Bjornulf_CivitAILoraSelectorPONY` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥👑 Load Lora SD1.5 (+Download from CivitAi)](#node-94) | `Bjornulf_CivitAILoraSelectorSD15` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥👑 Load Lora SDXL (+Download from CivitAi)](#node-95) | `Bjornulf_CivitAILoraSelectorSDXL` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥👑 Load Lora with Path](#node-96) | `Bjornulf_LoaderLoraWithPath` | 4 / 1 | `MODEL` · `CLIP` · `STRING` |
| [📥👑📹 Load Lora Hunyuan Video (+Download from CivitAi)](#node-97) | `Bjornulf_CivitAILoraSelectorHunyuan` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥🖼 Load Image with Transparency From Path](#node-98) | `Bjornulf_LoadImageWithTransparencyFromPath` | 1 / 0 | `IMAGE` · `MASK` · `STRING` |
| [📥🖼 Load Image with Transparency ▢](#node-99) | `Bjornulf_LoadImageWithTransparency` | 1 / 0 | `IMAGE` · `MASK` · `STRING` |
| [📥🖼📂 Load Images from output folder](#node-100) | `Bjornulf_LoadImagesFromSelectedFolder` | 1 / 0 | `IMAGE` |

<a name="node-91"></a>

### 📥 Load Text From Path

工作流标识 `Bjornulf_LoadTextFromPath`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load Text From Path"]
    A["file_path · STRING"] -->|必填| N
    N -->|输出| Z["text · STRING<br/>filename · STRING<br/>full_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `file_path` | `STRING` | 文本 |
| 输出 1 | `text` | `STRING` | 文本 |
| 输出 2 | `filename` | `STRING` | 文本 |
| 输出 3 | `full_path` | `STRING` | 文本 |

<a name="node-92"></a>

### 📥🅰️ Load Global Variables

工作流标识 `Bjornulf_LoadGlobalVariables`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load Global Variables"]
    A["seed · INT"] -->|必填| N
    B["filename · STRING<br/>file_list · COMBO<br/>connect_to_workflow · *"] -->|可选| N
    N -->|输出| Z["variables · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `filename` | `STRING` | 文本 |
| 可选 | `file_list` | `COMBO` | 下拉选项 |
| 可选 | `connect_to_workflow` | `*` | 接线输入 |
| 输出 1 | `variables` | `STRING` | 文本 |

<a name="node-93"></a>

### 📥👑 Load Lora Pony (+Download from CivitAi)

工作流标识 `Bjornulf_CivitAILoraSelectorPONY`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load Lora Pony (+Download from CivitAi)"]
    A["image · COMBO<br/>model · MODEL<br/>clip · CLIP<br/>strength_model · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>name · STRING<br/>civitai_url · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `strength_model` | `FLOAT` | -20.0 ～ 20.0 |
| 必填 | `strength_clip` | `FLOAT` | -20.0 ～ 20.0 |
| 必填 | `civitai_token` | `STRING` | 文本 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `name` | `STRING` | 文本 |
| 输出 4 | `civitai_url` | `STRING` | 文本 |
| 输出 5 | `trigger_words` | `STRING` | 文本 |

<a name="node-94"></a>

### 📥👑 Load Lora SD1.5 (+Download from CivitAi)

工作流标识 `Bjornulf_CivitAILoraSelectorSD15`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load Lora SD1.5 (+Download from CivitAi)"]
    A["image · COMBO<br/>model · MODEL<br/>clip · CLIP<br/>strength_model · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>name · STRING<br/>civitai_url · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `strength_model` | `FLOAT` | -20.0 ～ 20.0 |
| 必填 | `strength_clip` | `FLOAT` | -20.0 ～ 20.0 |
| 必填 | `civitai_token` | `STRING` | 文本 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `name` | `STRING` | 文本 |
| 输出 4 | `civitai_url` | `STRING` | 文本 |
| 输出 5 | `trigger_words` | `STRING` | 文本 |

<a name="node-95"></a>

### 📥👑 Load Lora SDXL (+Download from CivitAi)

工作流标识 `Bjornulf_CivitAILoraSelectorSDXL`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load Lora SDXL (+Download from CivitAi)"]
    A["image · COMBO<br/>model · MODEL<br/>clip · CLIP<br/>strength_model · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>name · STRING<br/>civitai_url · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `strength_model` | `FLOAT` | -20.0 ～ 20.0 |
| 必填 | `strength_clip` | `FLOAT` | -20.0 ～ 20.0 |
| 必填 | `civitai_token` | `STRING` | 文本 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `name` | `STRING` | 文本 |
| 输出 4 | `civitai_url` | `STRING` | 文本 |
| 输出 5 | `trigger_words` | `STRING` | 文本 |

<a name="node-96"></a>

### 📥👑 Load Lora with Path

工作流标识 `Bjornulf_LoaderLoraWithPath`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load Lora with Path"]
    A["model · MODEL<br/>lora_path · STRING<br/>strength_model · FLOAT<br/>strength_clip · FLOAT"] -->|必填| N
    B["clip · CLIP"] -->|可选| N
    N -->|输出| Z["MODEL<br/>CLIP<br/>STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `lora_path` | `STRING` | 文本 |
| 必填 | `strength_model` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `strength_clip` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 3 | `STRING` | `STRING` | 文本 |

<a name="node-97"></a>

### 📥👑📹 Load Lora Hunyuan Video (+Download from CivitAi)

工作流标识 `Bjornulf_CivitAILoraSelectorHunyuan`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load Lora Hunyuan Video (+Download from CivitAi)"]
    A["image · COMBO<br/>model · MODEL<br/>clip · CLIP<br/>strength_model · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>name · STRING<br/>civitai_url · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `strength_model` | `FLOAT` | -20.0 ～ 20.0 |
| 必填 | `strength_clip` | `FLOAT` | -20.0 ～ 20.0 |
| 必填 | `civitai_token` | `STRING` | 文本 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `name` | `STRING` | 文本 |
| 输出 4 | `civitai_url` | `STRING` | 文本 |
| 输出 5 | `trigger_words` | `STRING` | 文本 |

<a name="node-98"></a>

### 📥🖼 Load Image with Transparency From Path

工作流标识 `Bjornulf_LoadImageWithTransparencyFromPath`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load Image with Transparency From Path"]
    A["image_path · STRING"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>image_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_path` | `STRING` | 文本 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `image_path` | `STRING` | 文本 |

<a name="node-99"></a>

### 📥🖼 Load Image with Transparency ▢

工作流标识 `Bjornulf_LoadImageWithTransparency`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load Image with Transparency"]
    A["image · COMBO"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>image_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `image_path` | `STRING` | 文本 |

<a name="node-100"></a>

### 📥🖼📂 Load Images from output folder

工作流标识 `Bjornulf_LoadImagesFromSelectedFolder`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load Images from output folder"]
    A["selected_folder · COMBO"] -->|必填| N
    N -->|输出| Z["Images resolution 1 · IMAGE<br/>Images resolution 2 · IMAGE<br/>Images resolution 3 · IMAGE<br/>Images resolution 4 · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `selected_folder` | `COMBO` | 下拉选项 |
| 输出 1 | `Images resolution 1` | `IMAGE` | 图像批次 |
| 输出 2 | `Images resolution 2` | `IMAGE` | 图像批次 |
| 输出 3 | `Images resolution 3` | `IMAGE` | 图像批次 |
| 输出 4 | `Images resolution 4` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)
