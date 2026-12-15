# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Bjornulf_ScramblerCharacter` · Menu `Bjornulf`

![🔀🎲 Text scrambler (🧑 Character) · wiring diagram](../docs-cn/art/node-111.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `seed` | `INT` | Integer |
| Optional | `image_styles` | `BOOLEAN` | Boolean |
| Optional | `ages` | `BOOLEAN` | Boolean |
| Optional | `sex` | `BOOLEAN` | Boolean |
| Optional | `body_types` | `BOOLEAN` | Boolean |
| Optional | `colors` | `BOOLEAN` | Boolean |
| Optional | `emotions` | `BOOLEAN` | Boolean |
| Optional | `nationalities` | `BOOLEAN` | Boolean |
| Optional | `clothing_head` | `BOOLEAN` | Boolean |
| Optional | `clothing_top` | `BOOLEAN` | Boolean |
| Optional | `clothing_bottom` | `BOOLEAN` | Boolean |
| Optional | `occupations` | `BOOLEAN` | Boolean |
| Optional | `sizes` | `BOOLEAN` | Boolean |
| Optional | `image_types` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-112"></a>

### 🔊 TTS Configuration ⚙

Workflow ID `Bjornulf_XTTSConfig` · Menu `Bjornulf`

![🔊 TTS Configuration ⚙ · wiring diagram](../docs-cn/art/node-112.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `TTS_url` | `STRING` | Text |
| Required | `language` | `COMBO` | Dropdown |
| Required | `speaker_wav` | `STRING` | Text |
| Output 1 | `TTS_URL` | `TTS_URL` | — |
| Output 2 | `TTS_LANGUAGE` | `TTS_LANGUAGE` | — |
| Output 3 | `TTS_SPEAKER` | `TTS_SPEAKER` | — |

<a name="node-113"></a>

### 🔊➜📝 STT - Speech to Text

Workflow ID `Bjornulf_SpeechToText` · Menu `Bjornulf`

![🔊➜📝 STT - Speech to Text · wiring diagram](../docs-cn/art/node-113.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_size` | `COMBO` | Dropdown |
| Optional | `AUDIO` | `AUDIO` | Audio |
| Optional | `audio_path` | `STRING` | Connected input |
| Optional | `video_path` | `STRING` | Connected input |
| Output 1 | `transcript` | `STRING` | Text |
| Output 2 | `detected_language` | `STRING` | Text |
| Output 3 | `language_name` | `STRING` | Text |

<a name="node-114"></a>

### 🔊📹 Audio Video Sync

Workflow ID `Bjornulf_AudioVideoSync` · Menu `Bjornulf`

![🔊📹 Audio Video Sync · wiring diagram](../docs-cn/art/node-114.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `max_speedup` | `FLOAT` | 1.0 to 10.0 |
| Required | `max_slowdown` | `FLOAT` | 0.1 to 1.0 |
| Optional | `IMAGES` | `IMAGE` | Image batch |
| Optional | `AUDIO` | `AUDIO` | Audio |
| Optional | `audio_path` | `STRING` | Connected input |
| Optional | `audio_duration` | `FLOAT` | 0.0 to 3600.0 |
| Optional | `video_path` | `STRING` | Connected input |
| Optional | `output_fps` | `FLOAT` | 1.0 to 120.0 |
| Output 1 | `sync_IMAGES` | `IMAGE` | Image batch |
| Output 2 | `sync_AUDIO` | `AUDIO` | Audio |
| Output 3 | `sync_audio_path` | `STRING` | Text |
| Output 4 | `sync_video_path` | `STRING` | Text |
| Output 5 | `input_video_duration` | `FLOAT` | Float |
| Output 6 | `sync_video_duration` | `FLOAT` | Float |
| Output 7 | `input_audio_duration` | `FLOAT` | Float |
| Output 8 | `sync_audio_duration` | `FLOAT` | Float |
| Output 9 | `sync_video_frame_count` | `INT` | Integer |

<a name="node-115"></a>

### 🔗 Combine (Texts)

Workflow ID `Bjornulf_CombineTexts` · Menu `Bjornulf`

![🔗 Combine (Texts) · wiring diagram](../docs-cn/art/node-115.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_of_inputs` | `INT` | 2 to 100 |
| Required | `delimiter` | `COMBO` | Dropdown |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-116"></a>

### 🔛✨ Anything Switch On/Off

Workflow ID `Bjornulf_SwitchAnything` · Menu `Bjornulf`

![🔛✨ Anything Switch On/Off · wiring diagram](../docs-cn/art/node-116.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anything` | `*` | Connected input |
| Required | `switch` | `BOOLEAN` | Boolean |
| Output 1 | `anything` | `*` | Wildcard |

<a name="node-117"></a>

### 🔛📝 Text Switch On/Off

Workflow ID `Bjornulf_SwitchText` · Menu `Bjornulf`

![🔛📝 Text Switch On/Off · wiring diagram](../docs-cn/art/node-117.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `STRING` | `STRING` | Connected input |
| Required | `switch` | `BOOLEAN` | Boolean |
| Required | `ONLY_ME_combine_text` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-118"></a>

### 🔢 Add line numbers

Workflow ID `Bjornulf_AddLineNumbers` · Menu `Bjornulf`

![🔢 Add line numbers · wiring diagram](../docs-cn/art/node-118.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-119"></a>

### 🔢🎲 Text with random Seed

Workflow ID `Bjornulf_TextToStringAndSeed` · Menu `Bjornulf`

![🔢🎲 Text with random Seed · wiring diagram](../docs-cn/art/node-119.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `seed` | `INT` | Integer |
| Output 1 | `text` | `STRING` | Text |
| Output 2 | `random_seed` | `INT` | Integer |

<a name="node-120"></a>

### 🔥📝 Image Text Generator 📝🔥

Workflow ID `Bjornulf_TextGenerator` · Menu `Bjornulf`

![🔥📝 Image Text Generator 📝🔥 · wiring diagram](../docs-cn/art/node-120.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Required | `camera_angle` | `COMBO` | Dropdown |
| Required | `shot_type` | `COMBO` | Dropdown |
| Required | `multi_char_action` | `COMBO` | Dropdown |
| Required | `CUSTOM_action` | `STRING` | Text |
| Required | `CUSTOM_PROMPT` | `STRING` | Text |
| Optional | `GEN_STYLE` | `GEN_STYLE,STRING` | — |
| Optional | `GEN_CHARACTER` | `GEN_CHARACTER,STRING` | — |
| Optional | `GEN_SCENE` | `GEN_SCENE,STRING` | — |
| Output 1 | `STRING` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)
