# Bjornulf\_custom\_nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [👁 Show (Int)](#node-51) | `Bjornulf_ShowInt` | 1 / 0 | 执行终点 |
| [👁 Show (JSON)](#node-52) | `Bjornulf_ShowJson` | 1 / 0 | 执行终点 |
| [👁 Show (String/Text)](#node-53) | `Bjornulf_ShowStringText` | 1 / 0 | 执行终点 |
| [👁 Show (Text, Int, Float)](#node-54) | `Bjornulf_ShowText` | 1 / 0 | 执行终点 |
| [👑 Combine Loras, Lora stack](#node-55) | `Bjornulf_AllLoraSelector` | 3 / 60 | `MODEL` · `CLIP` · `STRING` |
| [👗 Text Generator (Outfit Female)](#node-56) | `Bjornulf_TextGeneratorOutfitFemale` | 28 / 0 | `GEN_OUTFIT,STRING` |
| [👚 Text Generator (Outfit Male)](#node-57) | `Bjornulf_TextGeneratorOutfitMale` | 24 / 0 | `GEN_OUTFIT,STRING` |
| [👨‍🦰📝 Text Generator (Character Male)](#node-58) | `Bjornulf_TextGeneratorCharacterMale` | 16 / 3 | `GEN_CHARACTER,STRING` |
| [👩‍🦰📝 Text Generator (Character Female)](#node-59) | `Bjornulf_TextGeneratorCharacterFemale` | 17 / 3 | `GEN_CHARACTER,STRING` |
| [👺➜▢ Convert mask to rectangle](#node-60) | `Bjornulf_BoundingRectangleMask` | 5 / 0 | `MASK` |

<a name="node-51"></a>

### 👁 Show (Int)

工作流标识 `Bjornulf_ShowInt`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Show (Int)"]
    A["INT"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `INT` | `INT` | 接线输入 |

可作为工作流执行终点。

<a name="node-52"></a>

### 👁 Show (JSON)

工作流标识 `Bjornulf_ShowJson`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Show (JSON)"]
    A["STRING"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `STRING` | `STRING` | 接线输入 |

可作为工作流执行终点。

<a name="node-53"></a>

### 👁 Show (String/Text)

工作流标识 `Bjornulf_ShowStringText`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Show (String/Text)"]
    A["STRING"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `STRING` | `STRING` | 接线输入 |

可作为工作流执行终点。

<a name="node-54"></a>

### 👁 Show (Text, Int, Float)

工作流标识 `Bjornulf_ShowText`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Show (Text  Int  Float)"]
    A["text_int_float · *"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text_int_float` | `*` | 接线输入 |

可作为工作流执行终点。

<a name="node-55"></a>

### 👑 Combine Loras, Lora stack

工作流标识 `Bjornulf_AllLoraSelector`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Combine Loras  Lora stack"]
    A["number_of_loras · INT<br/>model · MODEL<br/>clip · CLIP"] -->|必填| N
    B["lora_1 · COMBO<br/>strength_model_1 · FLOAT<br/>strength_clip_1 · FLOAT<br/>lora_2 · COMBO<br/>另有 56 项"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>lora_paths · STRING<br/>lora_names · STRING<br/>另有 1 项"]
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
| 可选 | `lora_1` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_1` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_1` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_2` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_2` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_2` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_3` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_3` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_3` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_4` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_4` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_4` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_5` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_5` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_5` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_6` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_6` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_6` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_7` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_7` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_7` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_8` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_8` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_8` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_9` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_9` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_9` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_10` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_10` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_10` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_11` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_11` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_11` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_12` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_12` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_12` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_13` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_13` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_13` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_14` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_14` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_14` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_15` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_15` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_15` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_16` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_16` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_16` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_17` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_17` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_17` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_18` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_18` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_18` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_19` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_19` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_19` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_20` | `COMBO` | 下拉选项 |
| 可选 | `strength_model_20` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `strength_clip_20` | `FLOAT` | -100.0 ～ 100.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `lora_paths` | `STRING` | 文本 |
| 输出 4 | `lora_names` | `STRING` | 文本 |
| 输出 5 | `lora_folders` | `STRING` | 文本 |

<a name="node-56"></a>

### 👗 Text Generator (Outfit Female)

工作流标识 `Bjornulf_TextGeneratorOutfitFemale`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Text Generator (Outfit Female)"]
    A["seed · INT<br/>top · COMBO<br/>COLOR_top · COMBO<br/>bottom · COMBO<br/>另有 24 项"] -->|必填| N
    N -->|输出| Z["GEN_OUTFIT · GEN_OUTFIT STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `top` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_top` | `COMBO` | 下拉选项 |
| 必填 | `bottom` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_bottom` | `COMBO` | 下拉选项 |
| 必填 | `dress` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_dress` | `COMBO` | 下拉选项 |
| 必填 | `full_body` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_full_body` | `COMBO` | 下拉选项 |
| 必填 | `footwear` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_footwear` | `COMBO` | 下拉选项 |
| 必填 | `head_item` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_head_item` | `COMBO` | 下拉选项 |
| 必填 | `eye_item` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_eye_item` | `COMBO` | 下拉选项 |
| 必填 | `mouth_item` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_mouth_item` | `COMBO` | 下拉选项 |
| 必填 | `accessories` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_accessories` | `COMBO` | 下拉选项 |
| 必填 | `armors` | `COMBO` | 下拉选项 |
| 必填 | `uniforms` | `COMBO` | 下拉选项 |
| 必填 | `material` | `COMBO` | 下拉选项 |
| 必填 | `pattern` | `COMBO` | 下拉选项 |
| 必填 | `style_details` | `COMBO` | 下拉选项 |
| 必填 | `style` | `COMBO` | 下拉选项 |
| 必填 | `cosplay` | `COMBO` | 下拉选项 |
| 必填 | `cosplay_description` | `BOOLEAN` | 布尔值 |
| 必填 | `CUSTOM_PROMPT` | `STRING` | 文本 |
| 输出 1 | `GEN_OUTFIT` | `GEN_OUTFIT,STRING` | — |

<a name="node-57"></a>

### 👚 Text Generator (Outfit Male)

工作流标识 `Bjornulf_TextGeneratorOutfitMale`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Text Generator (Outfit Male)"]
    A["seed · INT<br/>top · COMBO<br/>COLOR_top · COMBO<br/>bottom · COMBO<br/>另有 20 项"] -->|必填| N
    N -->|输出| Z["GEN_OUTFIT · GEN_OUTFIT STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `top` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_top` | `COMBO` | 下拉选项 |
| 必填 | `bottom` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_bottom` | `COMBO` | 下拉选项 |
| 必填 | `footwear` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_footwear` | `COMBO` | 下拉选项 |
| 必填 | `head_item` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_head_item` | `COMBO` | 下拉选项 |
| 必填 | `eye_item` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_eye_item` | `COMBO` | 下拉选项 |
| 必填 | `mouth_item` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_mouth_item` | `COMBO` | 下拉选项 |
| 必填 | `accessories` | `COMBO` | 下拉选项 |
| 必填 | `COLOR_accessories` | `COMBO` | 下拉选项 |
| 必填 | `armors` | `COMBO` | 下拉选项 |
| 必填 | `uniforms` | `COMBO` | 下拉选项 |
| 必填 | `material` | `COMBO` | 下拉选项 |
| 必填 | `pattern` | `COMBO` | 下拉选项 |
| 必填 | `style_details` | `COMBO` | 下拉选项 |
| 必填 | `style` | `COMBO` | 下拉选项 |
| 必填 | `cosplay` | `COMBO` | 下拉选项 |
| 必填 | `cosplay_description` | `BOOLEAN` | 布尔值 |
| 必填 | `CUSTOM_PROMPT` | `STRING` | 文本 |
| 输出 1 | `GEN_OUTFIT` | `GEN_OUTFIT,STRING` | — |

<a name="node-58"></a>

### 👨‍🦰📝 Text Generator (Character Male)

工作流标识 `Bjornulf_TextGeneratorCharacterMale`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Text Generator (Character Male)"]
    A["enabled · BOOLEAN<br/>number_of_characters · INT<br/>seed · INT<br/>location_on_image · COMBO<br/>另有 12 项"] -->|必填| N
    B["add_GEN_CHARACTER · GEN_CHARACTER STRING<br/>GEN_OUTFIT · GEN_OUTFIT STRING<br/>GEN_POSE · GEN_POSE STRING"] -->|可选| N
    N -->|输出| Z["GEN_CHARACTER · GEN_CHARACTER STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `number_of_characters` | `INT` | 1 ～ 10 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `location_on_image` | `COMBO` | 下拉选项 |
| 必填 | `ethnicity` | `COMBO` | 下拉选项 |
| 必填 | `ethnicity_description` | `BOOLEAN` | 布尔值 |
| 必填 | `nationality` | `COMBO` | 下拉选项 |
| 必填 | `age` | `COMBO` | 下拉选项 |
| 必填 | `add_specific_age` | `STRING` | 文本 |
| 必填 | `body_shape` | `COMBO` | 下拉选项 |
| 必填 | `skin_tone` | `COMBO` | 下拉选项 |
| 必填 | `facial_hair` | `COMBO` | 下拉选项 |
| 必填 | `eye_color` | `COMBO` | 下拉选项 |
| 必填 | `hair_style` | `COMBO` | 下拉选项 |
| 必填 | `hair_color` | `COMBO` | 下拉选项 |
| 必填 | `CUSTOM_PROMPT` | `STRING` | 文本 |
| 可选 | `add_GEN_CHARACTER` | `GEN_CHARACTER,STRING` | — |
| 可选 | `GEN_OUTFIT` | `GEN_OUTFIT,STRING` | — |
| 可选 | `GEN_POSE` | `GEN_POSE,STRING` | — |
| 输出 1 | `GEN_CHARACTER` | `GEN_CHARACTER,STRING` | — |

<a name="node-59"></a>

### 👩‍🦰📝 Text Generator (Character Female)

工作流标识 `Bjornulf_TextGeneratorCharacterFemale`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Text Generator (Character Female)"]
    A["enabled · BOOLEAN<br/>number_of_characters · INT<br/>seed · INT<br/>location_on_image · COMBO<br/>另有 13 项"] -->|必填| N
    B["add_GEN_CHARACTER · GEN_CHARACTER STRING<br/>GEN_OUTFIT · GEN_OUTFIT STRING<br/>GEN_POSE · GEN_POSE STRING"] -->|可选| N
    N -->|输出| Z["GEN_CHARACTER · GEN_CHARACTER STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `number_of_characters` | `INT` | 1 ～ 10 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `location_on_image` | `COMBO` | 下拉选项 |
| 必填 | `ethnicity` | `COMBO` | 下拉选项 |
| 必填 | `ethnicity_description` | `BOOLEAN` | 布尔值 |
| 必填 | `nationality` | `COMBO` | 下拉选项 |
| 必填 | `age` | `COMBO` | 下拉选项 |
| 必填 | `add_specific_age` | `STRING` | 文本 |
| 必填 | `body_shape` | `COMBO` | 下拉选项 |
| 必填 | `breasts` | `COMBO` | 下拉选项 |
| 必填 | `ass` | `COMBO` | 下拉选项 |
| 必填 | `skin_tone` | `COMBO` | 下拉选项 |
| 必填 | `eye_color` | `COMBO` | 下拉选项 |
| 必填 | `hair_style` | `COMBO` | 下拉选项 |
| 必填 | `hair_color` | `COMBO` | 下拉选项 |
| 必填 | `CUSTOM_PROMPT` | `STRING` | 文本 |
| 可选 | `add_GEN_CHARACTER` | `GEN_CHARACTER,STRING` | — |
| 可选 | `GEN_OUTFIT` | `GEN_OUTFIT,STRING` | — |
| 可选 | `GEN_POSE` | `GEN_POSE,STRING` | — |
| 输出 1 | `GEN_CHARACTER` | `GEN_CHARACTER,STRING` | — |

<a name="node-60"></a>

### 👺➜▢ Convert mask to rectangle

工作流标识 `Bjornulf_BoundingRectangleMask`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Convert mask to rectangle"]
    A["mask · MASK<br/>up · INT<br/>down · INT<br/>right · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `up` | `INT` | -10000 ～ 10000 |
| 必填 | `down` | `INT` | -10000 ～ 10000 |
| 必填 | `right` | `INT` | -10000 ～ 10000 |
| 必填 | `left` | `INT` | -10000 ～ 10000 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)
