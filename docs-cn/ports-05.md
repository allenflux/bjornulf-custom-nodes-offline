# Bjornulf\_custom\_nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [🎨📝 Text Generator (Style)](#node-41) | `Bjornulf_TextGeneratorStyle` | 8 / 0 | `GEN_STYLE,STRING` |
| [🎲 Random (Model+Clip+Vae)](#node-42) | `Bjornulf_RandomModelClipVae` | 8 / 0 | `MODEL` · `CLIP` · `VAE` |
| [🎲 Random (Texts)](#node-43) | `Bjornulf_RandomTexts` | 3 / 0 | `STRING` |
| [🎲 Random Float](#node-44) | `Bjornulf_RandomFloatNode` | 3 / 0 | `FLOAT` · `STRING` |
| [🎲 Random Integer](#node-45) | `Bjornulf_RandomIntNode` | 3 / 0 | `INT` · `STRING` |
| [🎲 Random line from input](#node-46) | `Bjornulf_RandomLineFromInput` | 2 / 0 | `STRING` |
| [🎲 Random Load checkpoint (Model Selector)](#node-47) | `Bjornulf_RandomModelSelector` | 1 / 11 | `MODEL` · `CLIP` · `VAE` … |
| [🎲👑 Random Lora Selector](#node-48) | `Bjornulf_RandomLoraSelector` | 5 / 11 | `MODEL` · `CLIP` · `STRING` |
| [🎲🖼 Random Image](#node-49) | `Bjornulf_RandomImage` | 1 / 0 | `IMAGE` |
| [👁 Show (Float)](#node-50) | `Bjornulf_ShowFloat` | 1 / 0 | 执行终点 |

<a name="node-41"></a>

### 🎨📝 Text Generator (Style)

工作流标识 `Bjornulf_TextGeneratorStyle`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Text Generator (Style)"]
    A["category · COMBO<br/>style · COMBO<br/>color_palette · COMBO<br/>lighting_type · COMBO<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["GEN_STYLE · GEN_STYLE STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `category` | `COMBO` | 下拉选项 |
| 必填 | `style` | `COMBO` | 下拉选项 |
| 必填 | `color_palette` | `COMBO` | 下拉选项 |
| 必填 | `lighting_type` | `COMBO` | 下拉选项 |
| 必填 | `mood` | `COMBO` | 下拉选项 |
| 必填 | `ambiance` | `COMBO` | 下拉选项 |
| 必填 | `CUSTOM_PROMPT` | `STRING` | 文本 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `GEN_STYLE` | `GEN_STYLE,STRING` | — |

<a name="node-42"></a>

### 🎲 Random (Model+Clip+Vae)

工作流标识 `Bjornulf_RandomModelClipVae`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Random (Model+Clip+Vae)"]
    A["number_of_inputs · INT<br/>model_1 · MODEL<br/>clip_1 · CLIP<br/>vae_1 · VAE<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["MODEL<br/>CLIP<br/>VAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_inputs` | `INT` | 2 ～ 10 |
| 必填 | `model_1` | `MODEL` | 接线输入 |
| 必填 | `clip_1` | `CLIP` | 接线输入 |
| 必填 | `vae_1` | `VAE` | 接线输入 |
| 必填 | `model_2` | `MODEL` | 接线输入 |
| 必填 | `clip_2` | `CLIP` | 接线输入 |
| 必填 | `vae_2` | `VAE` | 接线输入 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 3 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-43"></a>

### 🎲 Random (Texts)

工作流标识 `Bjornulf_RandomTexts`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Random (Texts)"]
    A["number_of_inputs · INT<br/>number_of_random · INT<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_inputs` | `INT` | 2 ～ 30 |
| 必填 | `number_of_random` | `INT` | 1 ～ 30 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `STRING` | `STRING` | 列表 |

<a name="node-44"></a>

### 🎲 Random Float

工作流标识 `Bjornulf_RandomFloatNode`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Random Float"]
    A["min_value · FLOAT<br/>max_value · FLOAT<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["FLOAT<br/>STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `min_value` | `FLOAT` | 浮点数 |
| 必填 | `max_value` | `FLOAT` | 浮点数 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 2 | `STRING` | `STRING` | 文本 |

<a name="node-45"></a>

### 🎲 Random Integer

工作流标识 `Bjornulf_RandomIntNode`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Random Integer"]
    A["min_value · INT<br/>max_value · INT<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["INT<br/>STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `min_value` | `INT` | 整数 |
| 必填 | `max_value` | `INT` | 整数 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `INT` | `INT` | 整数 |
| 输出 2 | `STRING` | `STRING` | 文本 |

<a name="node-46"></a>

### 🎲 Random line from input

工作流标识 `Bjornulf_RandomLineFromInput`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Random line from input"]
    A["text · STRING<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-47"></a>

### 🎲 Random Load checkpoint (Model Selector)

工作流标识 `Bjornulf_RandomModelSelector`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Random Load checkpoint (Model Selector)"]
    A["number_of_models · INT"] -->|必填| N
    B["model_1 · COMBO<br/>model_2 · COMBO<br/>model_3 · COMBO<br/>model_4 · COMBO<br/>另有 7 项"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>model_path · STRING<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_models` | `INT` | 1 ～ 20 |
| 可选 | `model_1` | `COMBO` | 下拉选项 |
| 可选 | `model_2` | `COMBO` | 下拉选项 |
| 可选 | `model_3` | `COMBO` | 下拉选项 |
| 可选 | `model_4` | `COMBO` | 下拉选项 |
| 可选 | `model_5` | `COMBO` | 下拉选项 |
| 可选 | `model_6` | `COMBO` | 下拉选项 |
| 可选 | `model_7` | `COMBO` | 下拉选项 |
| 可选 | `model_8` | `COMBO` | 下拉选项 |
| 可选 | `model_9` | `COMBO` | 下拉选项 |
| 可选 | `model_10` | `COMBO` | 下拉选项 |
| 可选 | `seed` | `INT` | 整数 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |
| 输出 4 | `model_path` | `STRING` | 文本 |
| 输出 5 | `model_name` | `STRING` | 文本 |
| 输出 6 | `model_folder` | `STRING` | 文本 |

<a name="node-48"></a>

### 🎲👑 Random Lora Selector

工作流标识 `Bjornulf_RandomLoraSelector`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Random Lora Selector"]
    A["number_of_loras · INT<br/>model · MODEL<br/>clip · CLIP<br/>strength_model · FLOAT<br/>另有 1 项"] -->|必填| N
    B["lora_1 · COMBO<br/>lora_2 · COMBO<br/>lora_3 · COMBO<br/>lora_4 · COMBO<br/>另有 7 项"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>lora_path · STRING<br/>lora_name · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_loras` | `INT` | 1 ～ 20 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `strength_model` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `strength_clip` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_1` | `COMBO` | 下拉选项 |
| 可选 | `lora_2` | `COMBO` | 下拉选项 |
| 可选 | `lora_3` | `COMBO` | 下拉选项 |
| 可选 | `lora_4` | `COMBO` | 下拉选项 |
| 可选 | `lora_5` | `COMBO` | 下拉选项 |
| 可选 | `lora_6` | `COMBO` | 下拉选项 |
| 可选 | `lora_7` | `COMBO` | 下拉选项 |
| 可选 | `lora_8` | `COMBO` | 下拉选项 |
| 可选 | `lora_9` | `COMBO` | 下拉选项 |
| 可选 | `lora_10` | `COMBO` | 下拉选项 |
| 可选 | `seed` | `INT` | 整数 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `lora_path` | `STRING` | 文本 |
| 输出 4 | `lora_name` | `STRING` | 文本 |
| 输出 5 | `lora_folder` | `STRING` | 文本 |

<a name="node-49"></a>

### 🎲🖼 Random Image

工作流标识 `Bjornulf_RandomImage`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Random Image"]
    A["number_of_images · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_images` | `INT` | 1 ～ 10 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-50"></a>

### 👁 Show (Float)

工作流标识 `Bjornulf_ShowFloat`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Show (Float)"]
    A["FLOAT"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `FLOAT` | `FLOAT` | 接线输入 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
