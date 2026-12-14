# Bjornulf\_custom\_nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [♻👑 Loop Lora Selector](#node-21) | `Bjornulf_LoopLoraSelector` | 3 / 60 | `MODEL` · `CLIP` · `STRING` |
| [♻👗 List Looper (Text Generator Outfits Female)](#node-22) | `Bjornulf_ListLooperOutfitFemale` | 18 / 0 | `*` |
| [♻👚 List Looper (Text Generator Outfits Male)](#node-23) | `Bjornulf_ListLooperOutfitMale` | 16 / 0 | `*` |
| [♻👨‍🦰👩‍🦰👾 List Looper (Text Generator Characters)](#node-24) | `Bjornulf_ListLooperCharacter` | 23 / 0 | `*` |
| [♻📑 Loop Sequential (input Lines)](#node-25) | `Bjornulf_LoopLinesSequential` | 2 / 0 | `STRING` · `INT` |
| [♻📑 Loop Sequential (Integer)](#node-26) | `Bjornulf_LoopIntegerSequential` | 3 / 0 | `INT` |
| [♻🔥📝 List Looper (Text Generator)](#node-27) | `Bjornulf_ListLooper` | 4 / 0 | `*` |
| [♻🖼 Loop (Images)](#node-28) | `Bjornulf_LoopImages` | 1 / 0 | `IMAGE` |
| [⚙📹 FFmpeg Configuration 📹⚙](#node-29) | `Bjornulf_FFmpegConfig` | 17 / 0 | `STRING` |
| [✒ Write Text](#node-30) | `Bjornulf_WriteText` | 1 / 0 | `STRING` |

<a name="node-21"></a>

### ♻👑 Loop Lora Selector

工作流标识 `Bjornulf_LoopLoraSelector`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Loop Lora Selector"]
    A["number_of_loras · INT<br/>model · MODEL<br/>clip · CLIP"] -->|必填| N
    B["lora_1 · COMBO<br/>strength_model_1 · FLOAT<br/>strength_clip_1 · FLOAT<br/>lora_2 · COMBO<br/>另有 56 项"] -->|可选| N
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
| 输出 1 | `model` | `MODEL` | 列表 |
| 输出 2 | `clip` | `CLIP` | 列表 |
| 输出 3 | `lora_path` | `STRING` | 列表 |
| 输出 4 | `lora_name` | `STRING` | 列表 |
| 输出 5 | `lora_folder` | `STRING` | 列表 |

<a name="node-22"></a>

### ♻👗 List Looper (Text Generator Outfits Female)

工作流标识 `Bjornulf_ListLooperOutfitFemale`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["List Looper (Text Generator Outfits Female)"]
    A["SELECTION · COMBO<br/>top · COMBO<br/>bottom · COMBO<br/>dress · COMBO<br/>另有 14 项"] -->|必填| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `SELECTION` | `COMBO` | 下拉选项 |
| 必填 | `top` | `COMBO` | 下拉选项 |
| 必填 | `bottom` | `COMBO` | 下拉选项 |
| 必填 | `dress` | `COMBO` | 下拉选项 |
| 必填 | `full_body` | `COMBO` | 下拉选项 |
| 必填 | `footwear` | `COMBO` | 下拉选项 |
| 必填 | `head_item` | `COMBO` | 下拉选项 |
| 必填 | `eye_item` | `COMBO` | 下拉选项 |
| 必填 | `mouth_item` | `COMBO` | 下拉选项 |
| 必填 | `accessories` | `COMBO` | 下拉选项 |
| 必填 | `armors` | `COMBO` | 下拉选项 |
| 必填 | `uniforms` | `COMBO` | 下拉选项 |
| 必填 | `material` | `COMBO` | 下拉选项 |
| 必填 | `pattern` | `COMBO` | 下拉选项 |
| 必填 | `style_details` | `COMBO` | 下拉选项 |
| 必填 | `style` | `COMBO` | 下拉选项 |
| 必填 | `cosplay` | `COMBO` | 下拉选项 |
| 必填 | `colors` | `COMBO` | 下拉选项 |
| 输出 1 | `*` | `*` | 列表 |

<a name="node-23"></a>

### ♻👚 List Looper (Text Generator Outfits Male)

工作流标识 `Bjornulf_ListLooperOutfitMale`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["List Looper (Text Generator Outfits Male)"]
    A["SELECTION · COMBO<br/>top · COMBO<br/>bottom · COMBO<br/>footwear · COMBO<br/>另有 12 项"] -->|必填| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `SELECTION` | `COMBO` | 下拉选项 |
| 必填 | `top` | `COMBO` | 下拉选项 |
| 必填 | `bottom` | `COMBO` | 下拉选项 |
| 必填 | `footwear` | `COMBO` | 下拉选项 |
| 必填 | `head_item` | `COMBO` | 下拉选项 |
| 必填 | `eye_item` | `COMBO` | 下拉选项 |
| 必填 | `mouth_item` | `COMBO` | 下拉选项 |
| 必填 | `accessories` | `COMBO` | 下拉选项 |
| 必填 | `armors` | `COMBO` | 下拉选项 |
| 必填 | `uniforms` | `COMBO` | 下拉选项 |
| 必填 | `material` | `COMBO` | 下拉选项 |
| 必填 | `pattern` | `COMBO` | 下拉选项 |
| 必填 | `style_details` | `COMBO` | 下拉选项 |
| 必填 | `style` | `COMBO` | 下拉选项 |
| 必填 | `cosplay` | `COMBO` | 下拉选项 |
| 必填 | `colors` | `COMBO` | 下拉选项 |
| 输出 1 | `*` | `*` | 列表 |

<a name="node-24"></a>

### ♻👨‍🦰👩‍🦰👾 List Looper (Text Generator Characters)

工作流标识 `Bjornulf_ListLooperCharacter`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["List Looper (Text Generator Characters)"]
    A["SELECTION · COMBO<br/>location_on_image · COMBO<br/>ethnicity · COMBO<br/>nationality · COMBO<br/>另有 19 项"] -->|必填| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `SELECTION` | `COMBO` | 下拉选项 |
| 必填 | `location_on_image` | `COMBO` | 下拉选项 |
| 必填 | `ethnicity` | `COMBO` | 下拉选项 |
| 必填 | `nationality` | `COMBO` | 下拉选项 |
| 必填 | `age_male` | `COMBO` | 下拉选项 |
| 必填 | `age_female` | `COMBO` | 下拉选项 |
| 必填 | `body_shape_female` | `COMBO` | 下拉选项 |
| 必填 | `body_shape_male` | `COMBO` | 下拉选项 |
| 必填 | `skin_tone` | `COMBO` | 下拉选项 |
| 必填 | `eye_color` | `COMBO` | 下拉选项 |
| 必填 | `hair_style` | `COMBO` | 下拉选项 |
| 必填 | `hair_color` | `COMBO` | 下拉选项 |
| 必填 | `facial_hair` | `COMBO` | 下拉选项 |
| 必填 | `breasts` | `COMBO` | 下拉选项 |
| 必填 | `ass` | `COMBO` | 下拉选项 |
| 必填 | `land_animal` | `COMBO` | 下拉选项 |
| 必填 | `water_animal` | `COMBO` | 下拉选项 |
| 必填 | `creature_type` | `COMBO` | 下拉选项 |
| 必填 | `creature_size` | `COMBO` | 下拉选项 |
| 必填 | `creature_temperament` | `COMBO` | 下拉选项 |
| 必填 | `creature_ability` | `COMBO` | 下拉选项 |
| 必填 | `creature_features` | `COMBO` | 下拉选项 |
| 必填 | `magical_properties` | `COMBO` | 下拉选项 |
| 输出 1 | `*` | `*` | 列表 |

<a name="node-25"></a>

### ♻📑 Loop Sequential (input Lines)

工作流标识 `Bjornulf_LoopLinesSequential`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Loop Sequential (input Lines)"]
    A["text · STRING<br/>jump · INT"] -->|必填| N
    N -->|输出| Z["current_line · STRING<br/>remaining_cycles · INT<br/>current_line_number · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `jump` | `INT` | 1 ～ 100 |
| 输出 1 | `current_line` | `STRING` | 文本 |
| 输出 2 | `remaining_cycles` | `INT` | 整数 |
| 输出 3 | `current_line_number` | `INT` | 整数 |

<a name="node-26"></a>

### ♻📑 Loop Sequential (Integer)

工作流标识 `Bjornulf_LoopIntegerSequential`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Loop Sequential (Integer)"]
    A["from_this · INT<br/>to_that · INT<br/>jump · INT"] -->|必填| N
    N -->|输出| Z["int_value · INT<br/>remaining_cycles · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `from_this` | `INT` | 1 ～ 50000 |
| 必填 | `to_that` | `INT` | 1 ～ 50000 |
| 必填 | `jump` | `INT` | 1 ～ 1000 |
| 输出 1 | `int_value` | `INT` | 整数 |
| 输出 2 | `remaining_cycles` | `INT` | 整数 |

<a name="node-27"></a>

### ♻🔥📝 List Looper (Text Generator)

工作流标识 `Bjornulf_ListLooper`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["List Looper (Text Generator)"]
    A["SELECTION · COMBO<br/>camera_angle · COMBO<br/>shot_type · COMBO<br/>multi_char_action · COMBO"] -->|必填| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `SELECTION` | `COMBO` | 下拉选项 |
| 必填 | `camera_angle` | `COMBO` | 下拉选项 |
| 必填 | `shot_type` | `COMBO` | 下拉选项 |
| 必填 | `multi_char_action` | `COMBO` | 下拉选项 |
| 输出 1 | `*` | `*` | 列表 |

<a name="node-28"></a>

### ♻🖼 Loop (Images)

工作流标识 `Bjornulf_LoopImages`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Loop (Images)"]
    A["number_of_images · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_images` | `INT` | 1 ～ 30 |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

<a name="node-29"></a>

### ⚙📹 FFmpeg Configuration 📹⚙

工作流标识 `Bjornulf_FFmpegConfig`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["FFmpeg Configuration"]
    A["ffmpeg_path · STRING<br/>container_format · COMBO<br/>video_codec · COMBO<br/>preset · COMBO<br/>另有 13 项"] -->|必填| N
    N -->|输出| Z["FFMPEG_CONFIG_JSON · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ffmpeg_path` | `STRING` | 文本 |
| 必填 | `container_format` | `COMBO` | 下拉选项 |
| 必填 | `video_codec` | `COMBO` | 下拉选项 |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `crf` | `INT` | 1 ～ 63 |
| 必填 | `pixel_format` | `COMBO` | 下拉选项 |
| 必填 | `force_fps` | `FLOAT` | 0.0 ～ 240.0 |
| 必填 | `enabled_change_resolution` | `BOOLEAN` | 布尔值 |
| 必填 | `width` | `INT` | 0 ～ 10000 |
| 必填 | `height` | `INT` | 0 ～ 10000 |
| 必填 | `enable_change_audio` | `BOOLEAN` | 布尔值 |
| 必填 | `audio_codec` | `COMBO` | 下拉选项 |
| 必填 | `enabled_audio_bitrate` | `BOOLEAN` | 布尔值 |
| 必填 | `audio_bitrate` | `STRING` | 文本 |
| 必填 | `enabled_static_video_bitrate` | `BOOLEAN` | 布尔值 |
| 必填 | `video_bitrate` | `STRING` | 文本 |
| 必填 | `force_transparency_webm` | `BOOLEAN` | 布尔值 |
| 输出 1 | `FFMPEG_CONFIG_JSON` | `STRING` | 文本 |

<a name="node-30"></a>

### ✒ Write Text

工作流标识 `Bjornulf_WriteText`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Write Text"]
    A["text · STRING"] -->|必填| N
    N -->|输出| Z["text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `text` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
