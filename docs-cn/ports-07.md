# Bjornulf\_custom\_nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [👺➜▢ Convert mask to rectangle (with Blur)](#node-61) | `Bjornulf_BoundingRectangleMaskBlur` | 10 / 0 | `MASK` |
| [👺🔪 Largest Mask Only](#node-62) | `Bjornulf_LargestMaskOnly` | 2 / 0 | `MASK` |
| [👾📝 Text Generator (Character Creature)](#node-63) | `Bjornulf_TextGeneratorCharacterCreature` | 14 / 1 | `GEN_CHARACTER,STRING` |
| [💃🕺📝 Text Generator (Character Pose)](#node-64) | `Bjornulf_TextGeneratorCharacterPose` | 14 / 2 | `GEN_POSE,STRING` |
| [💾 Huggingface Downloader](#node-65) | `Bjornulf_HuggingFaceDownloader` | 4 / 1 | `STRING` |
| [💾 Save Text](#node-66) | `Bjornulf_SaveText` | 2 / 0 | `STRING` |
| [💾🅰️ Save Global Variables](#node-67) | `Bjornulf_SaveGlobalVariables` | 2 / 1 | `STRING` |
| [💾📹 Save Video (tmp\_api.mp4/mkv/webm) ⚠️💣](#node-68) | `Bjornulf_SaveTmpVideo` | 1 / 0 | 执行终点 |
| [💾🔊 Save Audio (tmp\_api.wav/mp3) ⚠️💣](#node-69) | `Bjornulf_SaveTmpAudio` | 0 / 2 | 执行终点 |
| [💾🖼 Save Image (exact path, exact name) ⚠️💣](#node-70) | `Bjornulf_SaveImagePath` | 2 / 0 | 执行终点 |

<a name="node-61"></a>

### 👺➜▢ Convert mask to rectangle (with Blur)

工作流标识 `Bjornulf_BoundingRectangleMaskBlur`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Convert mask to rectangle (with Blur)"]
    A["mask · MASK<br/>up · INT<br/>down · INT<br/>right · INT<br/>另有 6 项"] -->|必填| N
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
| 必填 | `blur_up` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `blur_down` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `blur_left` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `blur_right` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `tapered_corners` | `BOOLEAN` | 布尔值 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-62"></a>

### 👺🔪 Largest Mask Only

工作流标识 `Bjornulf_LargestMaskOnly`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Largest Mask Only"]
    A["mask · MASK<br/>num_masks · INT"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `num_masks` | `INT` | 1 ～ 10 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-63"></a>

### 👾📝 Text Generator (Character Creature)

工作流标识 `Bjornulf_TextGeneratorCharacterCreature`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Text Generator (Character Creature)"]
    A["enabled · BOOLEAN<br/>number_of_creatures · INT<br/>seed · INT<br/>location_on_image · COMBO<br/>另有 10 项"] -->|必填| N
    B["add_GEN_CHARACTER · GEN_CHARACTER STRING"] -->|可选| N
    N -->|输出| Z["GEN_CHARACTER · GEN_CHARACTER STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `number_of_creatures` | `INT` | 1 ～ 10 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `location_on_image` | `COMBO` | 下拉选项 |
| 必填 | `creature_type` | `COMBO` | 下拉选项 |
| 必填 | `show_creature_description` | `BOOLEAN` | 布尔值 |
| 必填 | `land_animal` | `COMBO` | 下拉选项 |
| 必填 | `water_animal` | `COMBO` | 下拉选项 |
| 必填 | `size` | `COMBO` | 下拉选项 |
| 必填 | `temperament` | `COMBO` | 下拉选项 |
| 必填 | `special_ability` | `COMBO` | 下拉选项 |
| 必填 | `features` | `COMBO` | 下拉选项 |
| 必填 | `magical_properties` | `COMBO` | 下拉选项 |
| 必填 | `CUSTOM_PROMPT` | `STRING` | 文本 |
| 可选 | `add_GEN_CHARACTER` | `GEN_CHARACTER,STRING` | — |
| 输出 1 | `GEN_CHARACTER` | `GEN_CHARACTER,STRING` | — |

<a name="node-64"></a>

### 💃🕺📝 Text Generator (Character Pose)

工作流标识 `Bjornulf_TextGeneratorCharacterPose`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Text Generator (Character Pose)"]
    A["seed · INT<br/>pose_view · COMBO<br/>pose_camera · COMBO<br/>pose_face · COMBO<br/>另有 10 项"] -->|必填| N
    B["GEN_OBJECT · GEN_OBJECT STRING<br/>add_GEN_POSE · GEN_POSE STRING"] -->|可选| N
    N -->|输出| Z["GEN_POSE · GEN_POSE STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `pose_view` | `COMBO` | 下拉选项 |
| 必填 | `pose_camera` | `COMBO` | 下拉选项 |
| 必填 | `pose_face` | `COMBO` | 下拉选项 |
| 必填 | `pose_arms` | `COMBO` | 下拉选项 |
| 必填 | `pose_legs` | `COMBO` | 下拉选项 |
| 必填 | `pose_body` | `COMBO` | 下拉选项 |
| 必填 | `pose_head_neck` | `COMBO` | 下拉选项 |
| 必填 | `pose_dynamic` | `COMBO` | 下拉选项 |
| 必填 | `pose_action` | `COMBO` | 下拉选项 |
| 必填 | `pose_sitting` | `COMBO` | 下拉选项 |
| 必填 | `pose_unique` | `COMBO` | 下拉选项 |
| 必填 | `pose_for_GEN_OBJECT` | `COMBO` | 下拉选项 |
| 必填 | `CUSTOM_PROMPT` | `STRING` | 文本 |
| 可选 | `GEN_OBJECT` | `GEN_OBJECT,STRING` | — |
| 可选 | `add_GEN_POSE` | `GEN_POSE,STRING` | — |
| 输出 1 | `GEN_POSE` | `GEN_POSE,STRING` | — |

<a name="node-65"></a>

### 💾 Huggingface Downloader

工作流标识 `Bjornulf_HuggingFaceDownloader`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Huggingface Downloader"]
    A["hf_token · STRING<br/>repo_id · STRING<br/>filename · STRING<br/>model_type · COMBO"] -->|必填| N
    B["custom_path · STRING"] -->|可选| N
    N -->|输出| Z["status · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `hf_token` | `STRING` | 文本 |
| 必填 | `repo_id` | `STRING` | 文本 |
| 必填 | `filename` | `STRING` | 文本 |
| 必填 | `model_type` | `COMBO` | 下拉选项 |
| 可选 | `custom_path` | `STRING` | 文本 |
| 输出 1 | `status` | `STRING` | 文本 |

<a name="node-66"></a>

### 💾 Save Text

工作流标识 `Bjornulf_SaveText`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Save Text"]
    A["text · STRING<br/>filepath · STRING"] -->|必填| N
    N -->|输出| Z["added_text · STRING<br/>complete_text · STRING<br/>filename · STRING<br/>full_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `filepath` | `STRING` | 文本 |
| 输出 1 | `added_text` | `STRING` | 文本 |
| 输出 2 | `complete_text` | `STRING` | 文本 |
| 输出 3 | `filename` | `STRING` | 文本 |
| 输出 4 | `full_path` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-67"></a>

### 💾🅰️ Save Global Variables

工作流标识 `Bjornulf_SaveGlobalVariables`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Save Global Variables"]
    A["variables · STRING<br/>mode · COMBO"] -->|必填| N
    B["filename · STRING"] -->|可选| N
    N -->|输出| Z["connect_to_workflow · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `variables` | `STRING` | 文本 |
| 必填 | `mode` | `COMBO` | `append` / `overwrite` |
| 可选 | `filename` | `STRING` | 文本 |
| 输出 1 | `connect_to_workflow` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-68"></a>

### 💾📹 Save Video (tmp\_api.mp4/mkv/webm) ⚠️💣

工作流标识 `Bjornulf_SaveTmpVideo`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Save Video (tmp_api.mp4/mkv/webm)"]
    A["video_path · STRING"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video_path` | `STRING` | 接线输入 |

可作为工作流执行终点。

<a name="node-69"></a>

### 💾🔊 Save Audio (tmp\_api.wav/mp3) ⚠️💣

工作流标识 `Bjornulf_SaveTmpAudio`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Save Audio (tmp_api.wav/mp3)"]
    B["audio · AUDIO<br/>audio_path · STRING"] -->|可选| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `audio` | `AUDIO` | 音频 |
| 可选 | `audio_path` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-70"></a>

### 💾🖼 Save Image (exact path, exact name) ⚠️💣

工作流标识 `Bjornulf_SaveImagePath`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Save Image (exact path  exact name)"]
    A["image · IMAGE<br/>path · STRING"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 接线输入 |
| 必填 | `path` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
