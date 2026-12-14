# Bjornulf\_custom\_nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [🔀🎲 Text scrambler (🧑 Character)](#node-111) | `Bjornulf_ScramblerCharacter` | 2 / 13 | `STRING` |
| [🔊 TTS Configuration ⚙](#node-112) | `Bjornulf_XTTSConfig` | 3 / 0 | `TTS_URL` · `TTS_LANGUAGE` · `TTS_SPEAKER` |
| [🔊➜📝 STT - Speech to Text](#node-113) | `Bjornulf_SpeechToText` | 1 / 3 | `STRING` |
| [🔊📹 Audio Video Sync](#node-114) | `Bjornulf_AudioVideoSync` | 2 / 6 | `IMAGE` · `AUDIO` · `STRING` … |
| [🔗 Combine (Texts)](#node-115) | `Bjornulf_CombineTexts` | 2 / 0 | `STRING` |
| [🔛✨ Anything Switch On/Off](#node-116) | `Bjornulf_SwitchAnything` | 2 / 0 | `*` |
| [🔛📝 Text Switch On/Off](#node-117) | `Bjornulf_SwitchText` | 3 / 0 | `STRING` |
| [🔢 Add line numbers](#node-118) | `Bjornulf_AddLineNumbers` | 1 / 0 | `STRING` |
| [🔢🎲 Text with random Seed](#node-119) | `Bjornulf_TextToStringAndSeed` | 2 / 0 | `STRING` · `INT` |
| [🔥📝 Image Text Generator 📝🔥](#node-120) | `Bjornulf_TextGenerator` | 6 / 3 | `STRING` |

<a name="node-111"></a>

### 🔀🎲 Text scrambler (🧑 Character)

工作流标识 `Bjornulf_ScramblerCharacter`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Text scrambler (  Character)"]
    A["text · STRING<br/>seed · INT"] -->|必填| N
    B["image_styles · BOOLEAN<br/>ages · BOOLEAN<br/>sex · BOOLEAN<br/>body_types · BOOLEAN<br/>另有 9 项"] -->|可选| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `image_styles` | `BOOLEAN` | 布尔值 |
| 可选 | `ages` | `BOOLEAN` | 布尔值 |
| 可选 | `sex` | `BOOLEAN` | 布尔值 |
| 可选 | `body_types` | `BOOLEAN` | 布尔值 |
| 可选 | `colors` | `BOOLEAN` | 布尔值 |
| 可选 | `emotions` | `BOOLEAN` | 布尔值 |
| 可选 | `nationalities` | `BOOLEAN` | 布尔值 |
| 可选 | `clothing_head` | `BOOLEAN` | 布尔值 |
| 可选 | `clothing_top` | `BOOLEAN` | 布尔值 |
| 可选 | `clothing_bottom` | `BOOLEAN` | 布尔值 |
| 可选 | `occupations` | `BOOLEAN` | 布尔值 |
| 可选 | `sizes` | `BOOLEAN` | 布尔值 |
| 可选 | `image_types` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-112"></a>

### 🔊 TTS Configuration ⚙

工作流标识 `Bjornulf_XTTSConfig`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["TTS Configuration"]
    A["TTS_url · STRING<br/>language · COMBO<br/>speaker_wav · STRING"] -->|必填| N
    N -->|输出| Z["TTS_URL<br/>TTS_LANGUAGE<br/>TTS_SPEAKER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `TTS_url` | `STRING` | 文本 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 必填 | `speaker_wav` | `STRING` | 文本 |
| 输出 1 | `TTS_URL` | `TTS_URL` | — |
| 输出 2 | `TTS_LANGUAGE` | `TTS_LANGUAGE` | — |
| 输出 3 | `TTS_SPEAKER` | `TTS_SPEAKER` | — |

<a name="node-113"></a>

### 🔊➜📝 STT - Speech to Text

工作流标识 `Bjornulf_SpeechToText`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["STT - Speech to Text"]
    A["model_size · COMBO"] -->|必填| N
    B["AUDIO<br/>audio_path · STRING<br/>video_path · STRING"] -->|可选| N
    N -->|输出| Z["transcript · STRING<br/>detected_language · STRING<br/>language_name · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_size` | `COMBO` | 下拉选项 |
| 可选 | `AUDIO` | `AUDIO` | 音频 |
| 可选 | `audio_path` | `STRING` | 接线输入 |
| 可选 | `video_path` | `STRING` | 接线输入 |
| 输出 1 | `transcript` | `STRING` | 文本 |
| 输出 2 | `detected_language` | `STRING` | 文本 |
| 输出 3 | `language_name` | `STRING` | 文本 |

<a name="node-114"></a>

### 🔊📹 Audio Video Sync

工作流标识 `Bjornulf_AudioVideoSync`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Audio Video Sync"]
    A["max_speedup · FLOAT<br/>max_slowdown · FLOAT"] -->|必填| N
    B["IMAGES · IMAGE<br/>AUDIO<br/>audio_path · STRING<br/>audio_duration · FLOAT<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["sync_IMAGES · IMAGE<br/>sync_AUDIO · AUDIO<br/>sync_audio_path · STRING<br/>sync_video_path · STRING<br/>另有 5 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `max_speedup` | `FLOAT` | 1.0 ～ 10.0 |
| 必填 | `max_slowdown` | `FLOAT` | 0.1 ～ 1.0 |
| 可选 | `IMAGES` | `IMAGE` | 图像批次 |
| 可选 | `AUDIO` | `AUDIO` | 音频 |
| 可选 | `audio_path` | `STRING` | 接线输入 |
| 可选 | `audio_duration` | `FLOAT` | 0.0 ～ 3600.0 |
| 可选 | `video_path` | `STRING` | 接线输入 |
| 可选 | `output_fps` | `FLOAT` | 1.0 ～ 120.0 |
| 输出 1 | `sync_IMAGES` | `IMAGE` | 图像批次 |
| 输出 2 | `sync_AUDIO` | `AUDIO` | 音频 |
| 输出 3 | `sync_audio_path` | `STRING` | 文本 |
| 输出 4 | `sync_video_path` | `STRING` | 文本 |
| 输出 5 | `input_video_duration` | `FLOAT` | 浮点数 |
| 输出 6 | `sync_video_duration` | `FLOAT` | 浮点数 |
| 输出 7 | `input_audio_duration` | `FLOAT` | 浮点数 |
| 输出 8 | `sync_audio_duration` | `FLOAT` | 浮点数 |
| 输出 9 | `sync_video_frame_count` | `INT` | 整数 |

<a name="node-115"></a>

### 🔗 Combine (Texts)

工作流标识 `Bjornulf_CombineTexts`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Combine (Texts)"]
    A["number_of_inputs · INT<br/>delimiter · COMBO"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_inputs` | `INT` | 2 ～ 100 |
| 必填 | `delimiter` | `COMBO` | 下拉选项 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-116"></a>

### 🔛✨ Anything Switch On/Off

工作流标识 `Bjornulf_SwitchAnything`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Anything Switch On/Off"]
    A["anything · *<br/>switch · BOOLEAN"] -->|必填| N
    N -->|输出| Z["anything · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anything` | `*` | 接线输入 |
| 必填 | `switch` | `BOOLEAN` | 布尔值 |
| 输出 1 | `anything` | `*` | 通配类型 |

<a name="node-117"></a>

### 🔛📝 Text Switch On/Off

工作流标识 `Bjornulf_SwitchText`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Text Switch On/Off"]
    A["STRING<br/>switch · BOOLEAN<br/>ONLY_ME_combine_text · BOOLEAN"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `STRING` | `STRING` | 接线输入 |
| 必填 | `switch` | `BOOLEAN` | 布尔值 |
| 必填 | `ONLY_ME_combine_text` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-118"></a>

### 🔢 Add line numbers

工作流标识 `Bjornulf_AddLineNumbers`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Add line numbers"]
    A["text · STRING"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-119"></a>

### 🔢🎲 Text with random Seed

工作流标识 `Bjornulf_TextToStringAndSeed`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Text with random Seed"]
    A["text · STRING<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["text · STRING<br/>random_seed · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `text` | `STRING` | 文本 |
| 输出 2 | `random_seed` | `INT` | 整数 |

<a name="node-120"></a>

### 🔥📝 Image Text Generator 📝🔥

工作流标识 `Bjornulf_TextGenerator`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Image Text Generator"]
    A["seed · INT<br/>camera_angle · COMBO<br/>shot_type · COMBO<br/>multi_char_action · COMBO<br/>另有 2 项"] -->|必填| N
    B["GEN_STYLE · GEN_STYLE STRING<br/>GEN_CHARACTER · GEN_CHARACTER STRING<br/>GEN_SCENE · GEN_SCENE STRING"] -->|可选| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `camera_angle` | `COMBO` | 下拉选项 |
| 必填 | `shot_type` | `COMBO` | 下拉选项 |
| 必填 | `multi_char_action` | `COMBO` | 下拉选项 |
| 必填 | `CUSTOM_action` | `STRING` | 文本 |
| 必填 | `CUSTOM_PROMPT` | `STRING` | 文本 |
| 可选 | `GEN_STYLE` | `GEN_STYLE,STRING` | — |
| 可选 | `GEN_CHARACTER` | `GEN_CHARACTER,STRING` | — |
| 可选 | `GEN_SCENE` | `GEN_SCENE,STRING` | — |
| 输出 1 | `STRING` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)
