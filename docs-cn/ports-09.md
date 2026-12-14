# Bjornulf\_custom\_nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [📝👈 Model-Clip-Vae selector (🎲 or ♻ or ♻📑)](#node-81) | `Bjornulf_ModelClipVaeSelector` | 13 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📝👈🅰️ Line selector (🎲 or ♻ or ♻📑)](#node-82) | `Bjornulf_LineSelector` | 7 / 1 | `STRING` · `INT` |
| [📝🔪 Text split in 10](#node-83) | `Bjornulf_TextSplitin10` | 3 / 0 | `STRING` |
| [📝🔪 Text split in 5](#node-84) | `Bjornulf_TextSplitin5` | 3 / 0 | `STRING` |
| [📥 Load checkpoint FLUX Dev (+Download from CivitAi)](#node-85) | `Bjornulf_CivitAIModelSelectorFLUX_D` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint FLUX Schnell (+Download from CivitAi)](#node-86) | `Bjornulf_CivitAIModelSelectorFLUX_S` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint Pony (+Download from CivitAi)](#node-87) | `Bjornulf_CivitAIModelSelectorPony` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint SD1.5 (+Download from CivitAi)](#node-88) | `Bjornulf_CivitAIModelSelectorSD15` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint SDXL (+Download from CivitAi)](#node-89) | `Bjornulf_CivitAIModelSelectorSDXL` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load Text From Bjornulf Folder](#node-90) | `Bjornulf_LoadTextFromFolder` | 1 / 0 | `STRING` |

<a name="node-81"></a>

### 📝👈 Model-Clip-Vae selector (🎲 or ♻ or ♻📑)

工作流标识 `Bjornulf_ModelClipVaeSelector`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Model-Clip-Vae selector (  or   or   )"]
    A["number_of_inputs · INT<br/>selected_number · INT<br/>model_1 · MODEL<br/>clip_1 · CLIP<br/>另有 9 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>current_selection · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_inputs` | `INT` | 2 ～ 10 |
| 必填 | `selected_number` | `INT` | 0 ～ 10 |
| 必填 | `model_1` | `MODEL` | 接线输入 |
| 必填 | `clip_1` | `CLIP` | 接线输入 |
| 必填 | `vae_1` | `VAE` | 接线输入 |
| 必填 | `model_2` | `MODEL` | 接线输入 |
| 必填 | `clip_2` | `CLIP` | 接线输入 |
| 必填 | `vae_2` | `VAE` | 接线输入 |
| 必填 | `RANDOM` | `BOOLEAN` | 布尔值 |
| 必填 | `LOOP` | `BOOLEAN` | 布尔值 |
| 必填 | `LOOP_SEQUENTIAL` | `BOOLEAN` | 布尔值 |
| 必填 | `jump` | `INT` | 1 ～ 10 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `model` | `MODEL` | 列表 |
| 输出 2 | `clip` | `CLIP` | 列表 |
| 输出 3 | `vae` | `VAE` | 列表 |
| 输出 4 | `current_selection` | `INT` | 整数 |

<a name="node-82"></a>

### 📝👈🅰️ Line selector (🎲 or ♻ or ♻📑)

工作流标识 `Bjornulf_LineSelector`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Line selector (  or   or   )"]
    A["text · STRING<br/>line_number · INT<br/>RANDOM · BOOLEAN<br/>LOOP · BOOLEAN<br/>另有 3 项"] -->|必填| N
    B["variables · STRING"] -->|可选| N
    N -->|输出| Z["text · STRING<br/>remaining_cycles · INT<br/>current_line · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `line_number` | `INT` | 0 ～ 99999 |
| 必填 | `RANDOM` | `BOOLEAN` | 布尔值 |
| 必填 | `LOOP` | `BOOLEAN` | 布尔值 |
| 必填 | `LOOP_SEQUENTIAL` | `BOOLEAN` | 布尔值 |
| 必填 | `jump` | `INT` | 1 ～ 100 |
| 必填 | `pick_random_variable` | `BOOLEAN` | 布尔值 |
| 可选 | `variables` | `STRING` | 接线输入 |
| 输出 1 | `text` | `STRING` | 列表 |
| 输出 2 | `remaining_cycles` | `INT` | 整数 |
| 输出 3 | `current_line` | `INT` | 整数 |

<a name="node-83"></a>

### 📝🔪 Text split in 10

工作流标识 `Bjornulf_TextSplitin10`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Text split in 10"]
    A["input_string · STRING<br/>delimiter · STRING<br/>ignore_before_equals · BOOLEAN"] -->|必填| N
    N -->|输出| Z["part1 · STRING<br/>part2 · STRING<br/>part3 · STRING<br/>part4 · STRING<br/>另有 6 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_string` | `STRING` | 接线输入 |
| 必填 | `delimiter` | `STRING` | 文本 |
| 必填 | `ignore_before_equals` | `BOOLEAN` | 布尔值 |
| 输出 1 | `part1` | `STRING` | 文本 |
| 输出 2 | `part2` | `STRING` | 文本 |
| 输出 3 | `part3` | `STRING` | 文本 |
| 输出 4 | `part4` | `STRING` | 文本 |
| 输出 5 | `part5` | `STRING` | 文本 |
| 输出 6 | `part6` | `STRING` | 文本 |
| 输出 7 | `part7` | `STRING` | 文本 |
| 输出 8 | `part8` | `STRING` | 文本 |
| 输出 9 | `part9` | `STRING` | 文本 |
| 输出 10 | `part10` | `STRING` | 文本 |

<a name="node-84"></a>

### 📝🔪 Text split in 5

工作流标识 `Bjornulf_TextSplitin5`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Text split in 5"]
    A["input_string · STRING<br/>delimiter · STRING<br/>ignore_before_equals · BOOLEAN"] -->|必填| N
    N -->|输出| Z["part1 · STRING<br/>part2 · STRING<br/>part3 · STRING<br/>part4 · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_string` | `STRING` | 接线输入 |
| 必填 | `delimiter` | `STRING` | 文本 |
| 必填 | `ignore_before_equals` | `BOOLEAN` | 布尔值 |
| 输出 1 | `part1` | `STRING` | 文本 |
| 输出 2 | `part2` | `STRING` | 文本 |
| 输出 3 | `part3` | `STRING` | 文本 |
| 输出 4 | `part4` | `STRING` | 文本 |
| 输出 5 | `part5` | `STRING` | 文本 |

<a name="node-85"></a>

### 📥 Load checkpoint FLUX Dev (+Download from CivitAi)

工作流标识 `Bjornulf_CivitAIModelSelectorFLUX_D`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load checkpoint FLUX Dev (+Download from CivitAi)"]
    A["image · COMBO<br/>civitai_token · STRING"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>name · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 必填 | `civitai_token` | `STRING` | 文本 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |
| 输出 4 | `name` | `STRING` | 文本 |
| 输出 5 | `civitai_url` | `STRING` | 文本 |

<a name="node-86"></a>

### 📥 Load checkpoint FLUX Schnell (+Download from CivitAi)

工作流标识 `Bjornulf_CivitAIModelSelectorFLUX_S`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load checkpoint FLUX Schnell (+Download from CivitAi)"]
    A["image · COMBO<br/>civitai_token · STRING"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>name · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 必填 | `civitai_token` | `STRING` | 文本 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |
| 输出 4 | `name` | `STRING` | 文本 |
| 输出 5 | `civitai_url` | `STRING` | 文本 |

<a name="node-87"></a>

### 📥 Load checkpoint Pony (+Download from CivitAi)

工作流标识 `Bjornulf_CivitAIModelSelectorPony`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load checkpoint Pony (+Download from CivitAi)"]
    A["image · COMBO<br/>civitai_token · STRING"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>name · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 必填 | `civitai_token` | `STRING` | 文本 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |
| 输出 4 | `name` | `STRING` | 文本 |
| 输出 5 | `civitai_url` | `STRING` | 文本 |

<a name="node-88"></a>

### 📥 Load checkpoint SD1.5 (+Download from CivitAi)

工作流标识 `Bjornulf_CivitAIModelSelectorSD15`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load checkpoint SD1.5 (+Download from CivitAi)"]
    A["image · COMBO<br/>civitai_token · STRING"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>name · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 必填 | `civitai_token` | `STRING` | 文本 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |
| 输出 4 | `name` | `STRING` | 文本 |
| 输出 5 | `civitai_url` | `STRING` | 文本 |

<a name="node-89"></a>

### 📥 Load checkpoint SDXL (+Download from CivitAi)

工作流标识 `Bjornulf_CivitAIModelSelectorSDXL`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load checkpoint SDXL (+Download from CivitAi)"]
    A["image · COMBO<br/>civitai_token · STRING"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>name · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 必填 | `civitai_token` | `STRING` | 文本 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |
| 输出 4 | `name` | `STRING` | 文本 |
| 输出 5 | `civitai_url` | `STRING` | 文本 |

<a name="node-90"></a>

### 📥 Load Text From Bjornulf Folder

工作流标识 `Bjornulf_LoadTextFromFolder`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Load Text From Bjornulf Folder"]
    A["text_file · COMBO"] -->|必填| N
    N -->|输出| Z["text · STRING<br/>filename · STRING<br/>full_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text_file` | `COMBO` | 下拉选项 |
| 输出 1 | `text` | `STRING` | 文本 |
| 输出 2 | `filename` | `STRING` | 文本 |
| 输出 3 | `full_path` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)
