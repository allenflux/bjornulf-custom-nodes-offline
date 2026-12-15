# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Bjornulf_LoopLoraSelector` · Menu `Bjornulf`

![♻👑 Loop Lora Selector · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_of_loras` | `INT` | 1 to 20 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Optional | `lora_1` | `COMBO` | Dropdown |
| Optional | `strength_model_1` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_1` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_2` | `COMBO` | Dropdown |
| Optional | `strength_model_2` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_2` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_3` | `COMBO` | Dropdown |
| Optional | `strength_model_3` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_3` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_4` | `COMBO` | Dropdown |
| Optional | `strength_model_4` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_4` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_5` | `COMBO` | Dropdown |
| Optional | `strength_model_5` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_5` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_6` | `COMBO` | Dropdown |
| Optional | `strength_model_6` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_6` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_7` | `COMBO` | Dropdown |
| Optional | `strength_model_7` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_7` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_8` | `COMBO` | Dropdown |
| Optional | `strength_model_8` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_8` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_9` | `COMBO` | Dropdown |
| Optional | `strength_model_9` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_9` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_10` | `COMBO` | Dropdown |
| Optional | `strength_model_10` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_10` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_11` | `COMBO` | Dropdown |
| Optional | `strength_model_11` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_11` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_12` | `COMBO` | Dropdown |
| Optional | `strength_model_12` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_12` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_13` | `COMBO` | Dropdown |
| Optional | `strength_model_13` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_13` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_14` | `COMBO` | Dropdown |
| Optional | `strength_model_14` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_14` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_15` | `COMBO` | Dropdown |
| Optional | `strength_model_15` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_15` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_16` | `COMBO` | Dropdown |
| Optional | `strength_model_16` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_16` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_17` | `COMBO` | Dropdown |
| Optional | `strength_model_17` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_17` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_18` | `COMBO` | Dropdown |
| Optional | `strength_model_18` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_18` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_19` | `COMBO` | Dropdown |
| Optional | `strength_model_19` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_19` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_20` | `COMBO` | Dropdown |
| Optional | `strength_model_20` | `FLOAT` | -100.0 to 100.0 |
| Optional | `strength_clip_20` | `FLOAT` | -100.0 to 100.0 |
| Output 1 | `model` | `MODEL` | List |
| Output 2 | `clip` | `CLIP` | List |
| Output 3 | `lora_path` | `STRING` | List |
| Output 4 | `lora_name` | `STRING` | List |
| Output 5 | `lora_folder` | `STRING` | List |

<a name="node-22"></a>

### ♻👗 List Looper (Text Generator Outfits Female)

Workflow ID `Bjornulf_ListLooperOutfitFemale` · Menu `Bjornulf`

![♻👗 List Looper (Text Generator Outfits Female) · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `SELECTION` | `COMBO` | Dropdown |
| Required | `top` | `COMBO` | Dropdown |
| Required | `bottom` | `COMBO` | Dropdown |
| Required | `dress` | `COMBO` | Dropdown |
| Required | `full_body` | `COMBO` | Dropdown |
| Required | `footwear` | `COMBO` | Dropdown |
| Required | `head_item` | `COMBO` | Dropdown |
| Required | `eye_item` | `COMBO` | Dropdown |
| Required | `mouth_item` | `COMBO` | Dropdown |
| Required | `accessories` | `COMBO` | Dropdown |
| Required | `armors` | `COMBO` | Dropdown |
| Required | `uniforms` | `COMBO` | Dropdown |
| Required | `material` | `COMBO` | Dropdown |
| Required | `pattern` | `COMBO` | Dropdown |
| Required | `style_details` | `COMBO` | Dropdown |
| Required | `style` | `COMBO` | Dropdown |
| Required | `cosplay` | `COMBO` | Dropdown |
| Required | `colors` | `COMBO` | Dropdown |
| Output 1 | `*` | `*` | List |

<a name="node-23"></a>

### ♻👚 List Looper (Text Generator Outfits Male)

Workflow ID `Bjornulf_ListLooperOutfitMale` · Menu `Bjornulf`

![♻👚 List Looper (Text Generator Outfits Male) · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `SELECTION` | `COMBO` | Dropdown |
| Required | `top` | `COMBO` | Dropdown |
| Required | `bottom` | `COMBO` | Dropdown |
| Required | `footwear` | `COMBO` | Dropdown |
| Required | `head_item` | `COMBO` | Dropdown |
| Required | `eye_item` | `COMBO` | Dropdown |
| Required | `mouth_item` | `COMBO` | Dropdown |
| Required | `accessories` | `COMBO` | Dropdown |
| Required | `armors` | `COMBO` | Dropdown |
| Required | `uniforms` | `COMBO` | Dropdown |
| Required | `material` | `COMBO` | Dropdown |
| Required | `pattern` | `COMBO` | Dropdown |
| Required | `style_details` | `COMBO` | Dropdown |
| Required | `style` | `COMBO` | Dropdown |
| Required | `cosplay` | `COMBO` | Dropdown |
| Required | `colors` | `COMBO` | Dropdown |
| Output 1 | `*` | `*` | List |

<a name="node-24"></a>

### ♻👨‍🦰👩‍🦰👾 List Looper (Text Generator Characters)

Workflow ID `Bjornulf_ListLooperCharacter` · Menu `Bjornulf`

![♻👨‍🦰👩‍🦰👾 List Looper (Text Generator Characters) · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `SELECTION` | `COMBO` | Dropdown |
| Required | `location_on_image` | `COMBO` | Dropdown |
| Required | `ethnicity` | `COMBO` | Dropdown |
| Required | `nationality` | `COMBO` | Dropdown |
| Required | `age_male` | `COMBO` | Dropdown |
| Required | `age_female` | `COMBO` | Dropdown |
| Required | `body_shape_female` | `COMBO` | Dropdown |
| Required | `body_shape_male` | `COMBO` | Dropdown |
| Required | `skin_tone` | `COMBO` | Dropdown |
| Required | `eye_color` | `COMBO` | Dropdown |
| Required | `hair_style` | `COMBO` | Dropdown |
| Required | `hair_color` | `COMBO` | Dropdown |
| Required | `facial_hair` | `COMBO` | Dropdown |
| Required | `breasts` | `COMBO` | Dropdown |
| Required | `ass` | `COMBO` | Dropdown |
| Required | `land_animal` | `COMBO` | Dropdown |
| Required | `water_animal` | `COMBO` | Dropdown |
| Required | `creature_type` | `COMBO` | Dropdown |
| Required | `creature_size` | `COMBO` | Dropdown |
| Required | `creature_temperament` | `COMBO` | Dropdown |
| Required | `creature_ability` | `COMBO` | Dropdown |
| Required | `creature_features` | `COMBO` | Dropdown |
| Required | `magical_properties` | `COMBO` | Dropdown |
| Output 1 | `*` | `*` | List |

<a name="node-25"></a>

### ♻📑 Loop Sequential (input Lines)

Workflow ID `Bjornulf_LoopLinesSequential` · Menu `Bjornulf`

![♻📑 Loop Sequential (input Lines) · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `jump` | `INT` | 1 to 100 |
| Output 1 | `current_line` | `STRING` | Text |
| Output 2 | `remaining_cycles` | `INT` | Integer |
| Output 3 | `current_line_number` | `INT` | Integer |

<a name="node-26"></a>

### ♻📑 Loop Sequential (Integer)

Workflow ID `Bjornulf_LoopIntegerSequential` · Menu `Bjornulf`

![♻📑 Loop Sequential (Integer) · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `from_this` | `INT` | 1 to 50000 |
| Required | `to_that` | `INT` | 1 to 50000 |
| Required | `jump` | `INT` | 1 to 1000 |
| Output 1 | `int_value` | `INT` | Integer |
| Output 2 | `remaining_cycles` | `INT` | Integer |

<a name="node-27"></a>

### ♻🔥📝 List Looper (Text Generator)

Workflow ID `Bjornulf_ListLooper` · Menu `Bjornulf`

![♻🔥📝 List Looper (Text Generator) · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `SELECTION` | `COMBO` | Dropdown |
| Required | `camera_angle` | `COMBO` | Dropdown |
| Required | `shot_type` | `COMBO` | Dropdown |
| Required | `multi_char_action` | `COMBO` | Dropdown |
| Output 1 | `*` | `*` | List |

<a name="node-28"></a>

### ♻🖼 Loop (Images)

Workflow ID `Bjornulf_LoopImages` · Menu `Bjornulf`

![♻🖼 Loop (Images) · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_of_images` | `INT` | 1 to 30 |
| Output 1 | `IMAGE` | `IMAGE` | List |

<a name="node-29"></a>

### ⚙📹 FFmpeg Configuration 📹⚙

Workflow ID `Bjornulf_FFmpegConfig` · Menu `Bjornulf`

![⚙📹 FFmpeg Configuration 📹⚙ · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ffmpeg_path` | `STRING` | Text |
| Required | `container_format` | `COMBO` | Dropdown |
| Required | `video_codec` | `COMBO` | Dropdown |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `crf` | `INT` | 1 to 63 |
| Required | `pixel_format` | `COMBO` | Dropdown |
| Required | `force_fps` | `FLOAT` | 0.0 to 240.0 |
| Required | `enabled_change_resolution` | `BOOLEAN` | Boolean |
| Required | `width` | `INT` | 0 to 10000 |
| Required | `height` | `INT` | 0 to 10000 |
| Required | `enable_change_audio` | `BOOLEAN` | Boolean |
| Required | `audio_codec` | `COMBO` | Dropdown |
| Required | `enabled_audio_bitrate` | `BOOLEAN` | Boolean |
| Required | `audio_bitrate` | `STRING` | Text |
| Required | `enabled_static_video_bitrate` | `BOOLEAN` | Boolean |
| Required | `video_bitrate` | `STRING` | Text |
| Required | `force_transparency_webm` | `BOOLEAN` | Boolean |
| Output 1 | `FFMPEG_CONFIG_JSON` | `STRING` | Text |

<a name="node-30"></a>

### ✒ Write Text

Workflow ID `Bjornulf_WriteText` · Menu `Bjornulf`

![✒ Write Text · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Output 1 | `text` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
