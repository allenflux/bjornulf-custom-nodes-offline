# Bjornulf Custom Nodes · 接线图册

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

![🔀🎲 Text scrambler (🧑 Character) · 接线图](art/node-111.svg)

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

![🔊 TTS Configuration ⚙ · 接线图](art/node-112.svg)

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

![🔊➜📝 STT - Speech to Text · 接线图](art/node-113.svg)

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

![🔊📹 Audio Video Sync · 接线图](art/node-114.svg)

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

![🔗 Combine (Texts) · 接线图](art/node-115.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_inputs` | `INT` | 2 ～ 100 |
| 必填 | `delimiter` | `COMBO` | 下拉选项 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-116"></a>

### 🔛✨ Anything Switch On/Off

工作流标识 `Bjornulf_SwitchAnything`　·　菜单 `Bjornulf`

![🔛✨ Anything Switch On/Off · 接线图](art/node-116.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anything` | `*` | 接线输入 |
| 必填 | `switch` | `BOOLEAN` | 布尔值 |
| 输出 1 | `anything` | `*` | 通配类型 |

<a name="node-117"></a>

### 🔛📝 Text Switch On/Off

工作流标识 `Bjornulf_SwitchText`　·　菜单 `Bjornulf`

![🔛📝 Text Switch On/Off · 接线图](art/node-117.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `STRING` | `STRING` | 接线输入 |
| 必填 | `switch` | `BOOLEAN` | 布尔值 |
| 必填 | `ONLY_ME_combine_text` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-118"></a>

### 🔢 Add line numbers

工作流标识 `Bjornulf_AddLineNumbers`　·　菜单 `Bjornulf`

![🔢 Add line numbers · 接线图](art/node-118.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-119"></a>

### 🔢🎲 Text with random Seed

工作流标识 `Bjornulf_TextToStringAndSeed`　·　菜单 `Bjornulf`

![🔢🎲 Text with random Seed · 接线图](art/node-119.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `text` | `STRING` | 文本 |
| 输出 2 | `random_seed` | `INT` | 整数 |

<a name="node-120"></a>

### 🔥📝 Image Text Generator 📝🔥

工作流标识 `Bjornulf_TextGenerator`　·　菜单 `Bjornulf`

![🔥📝 Image Text Generator 📝🔥 · 接线图](art/node-120.svg)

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
