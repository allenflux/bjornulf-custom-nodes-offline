# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [👺➜▢ Convert mask to rectangle (with Blur)](#node-61) | `Bjornulf_BoundingRectangleMaskBlur` | 10 / 0 | `MASK` |
| [👺🔪 Largest Mask Only](#node-62) | `Bjornulf_LargestMaskOnly` | 2 / 0 | `MASK` |
| [👾📝 Text Generator (Character Creature)](#node-63) | `Bjornulf_TextGeneratorCharacterCreature` | 14 / 1 | `GEN_CHARACTER,STRING` |
| [💃🕺📝 Text Generator (Character Pose)](#node-64) | `Bjornulf_TextGeneratorCharacterPose` | 14 / 2 | `GEN_POSE,STRING` |
| [💾 Huggingface Downloader](#node-65) | `Bjornulf_HuggingFaceDownloader` | 4 / 1 | `STRING` |
| [💾 Save Text](#node-66) | `Bjornulf_SaveText` | 2 / 0 | `STRING` |
| [💾🅰️ Save Global Variables](#node-67) | `Bjornulf_SaveGlobalVariables` | 2 / 1 | `STRING` |
| [💾📹 Save Video (tmp\_api.mp4/mkv/webm) ⚠️💣](#node-68) | `Bjornulf_SaveTmpVideo` | 1 / 0 | Output node |
| [💾🔊 Save Audio (tmp\_api.wav/mp3) ⚠️💣](#node-69) | `Bjornulf_SaveTmpAudio` | 0 / 2 | Output node |
| [💾🖼 Save Image (exact path, exact name) ⚠️💣](#node-70) | `Bjornulf_SaveImagePath` | 2 / 0 | Output node |

<a name="node-61"></a>

### 👺➜▢ Convert mask to rectangle (with Blur)

Workflow ID `Bjornulf_BoundingRectangleMaskBlur` · Menu `Bjornulf`

![👺➜▢ Convert mask to rectangle (with Blur) · wiring diagram](../docs-cn/art/node-061.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `up` | `INT` | -10000 to 10000 |
| Required | `down` | `INT` | -10000 to 10000 |
| Required | `right` | `INT` | -10000 to 10000 |
| Required | `left` | `INT` | -10000 to 10000 |
| Required | `blur_up` | `FLOAT` | 0.0 to 100.0 |
| Required | `blur_down` | `FLOAT` | 0.0 to 100.0 |
| Required | `blur_left` | `FLOAT` | 0.0 to 100.0 |
| Required | `blur_right` | `FLOAT` | 0.0 to 100.0 |
| Required | `tapered_corners` | `BOOLEAN` | Boolean |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-62"></a>

### 👺🔪 Largest Mask Only

Workflow ID `Bjornulf_LargestMaskOnly` · Menu `Bjornulf`

![👺🔪 Largest Mask Only · wiring diagram](../docs-cn/art/node-062.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `num_masks` | `INT` | 1 to 10 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-63"></a>

### 👾📝 Text Generator (Character Creature)

Workflow ID `Bjornulf_TextGeneratorCharacterCreature` · Menu `Bjornulf`

![👾📝 Text Generator (Character Creature) · wiring diagram](../docs-cn/art/node-063.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `number_of_creatures` | `INT` | 1 to 10 |
| Required | `seed` | `INT` | Integer |
| Required | `location_on_image` | `COMBO` | Dropdown |
| Required | `creature_type` | `COMBO` | Dropdown |
| Required | `show_creature_description` | `BOOLEAN` | Boolean |
| Required | `land_animal` | `COMBO` | Dropdown |
| Required | `water_animal` | `COMBO` | Dropdown |
| Required | `size` | `COMBO` | Dropdown |
| Required | `temperament` | `COMBO` | Dropdown |
| Required | `special_ability` | `COMBO` | Dropdown |
| Required | `features` | `COMBO` | Dropdown |
| Required | `magical_properties` | `COMBO` | Dropdown |
| Required | `CUSTOM_PROMPT` | `STRING` | Text |
| Optional | `add_GEN_CHARACTER` | `GEN_CHARACTER,STRING` | — |
| Output 1 | `GEN_CHARACTER` | `GEN_CHARACTER,STRING` | — |

<a name="node-64"></a>

### 💃🕺📝 Text Generator (Character Pose)

Workflow ID `Bjornulf_TextGeneratorCharacterPose` · Menu `Bjornulf`

![💃🕺📝 Text Generator (Character Pose) · wiring diagram](../docs-cn/art/node-064.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Required | `pose_view` | `COMBO` | Dropdown |
| Required | `pose_camera` | `COMBO` | Dropdown |
| Required | `pose_face` | `COMBO` | Dropdown |
| Required | `pose_arms` | `COMBO` | Dropdown |
| Required | `pose_legs` | `COMBO` | Dropdown |
| Required | `pose_body` | `COMBO` | Dropdown |
| Required | `pose_head_neck` | `COMBO` | Dropdown |
| Required | `pose_dynamic` | `COMBO` | Dropdown |
| Required | `pose_action` | `COMBO` | Dropdown |
| Required | `pose_sitting` | `COMBO` | Dropdown |
| Required | `pose_unique` | `COMBO` | Dropdown |
| Required | `pose_for_GEN_OBJECT` | `COMBO` | Dropdown |
| Required | `CUSTOM_PROMPT` | `STRING` | Text |
| Optional | `GEN_OBJECT` | `GEN_OBJECT,STRING` | — |
| Optional | `add_GEN_POSE` | `GEN_POSE,STRING` | — |
| Output 1 | `GEN_POSE` | `GEN_POSE,STRING` | — |

<a name="node-65"></a>

### 💾 Huggingface Downloader

Workflow ID `Bjornulf_HuggingFaceDownloader` · Menu `Bjornulf`

![💾 Huggingface Downloader · wiring diagram](../docs-cn/art/node-065.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `hf_token` | `STRING` | Text |
| Required | `repo_id` | `STRING` | Text |
| Required | `filename` | `STRING` | Text |
| Required | `model_type` | `COMBO` | Dropdown |
| Optional | `custom_path` | `STRING` | Text |
| Output 1 | `status` | `STRING` | Text |

<a name="node-66"></a>

### 💾 Save Text

Workflow ID `Bjornulf_SaveText` · Menu `Bjornulf`

![💾 Save Text · wiring diagram](../docs-cn/art/node-066.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `filepath` | `STRING` | Text |
| Output 1 | `added_text` | `STRING` | Text |
| Output 2 | `complete_text` | `STRING` | Text |
| Output 3 | `filename` | `STRING` | Text |
| Output 4 | `full_path` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-67"></a>

### 💾🅰️ Save Global Variables

Workflow ID `Bjornulf_SaveGlobalVariables` · Menu `Bjornulf`

![💾🅰️ Save Global Variables · wiring diagram](../docs-cn/art/node-067.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `variables` | `STRING` | Text |
| Required | `mode` | `COMBO` | `append` / `overwrite` |
| Optional | `filename` | `STRING` | Text |
| Output 1 | `connect_to_workflow` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-68"></a>

### 💾📹 Save Video (tmp\_api.mp4/mkv/webm) ⚠️💣

Workflow ID `Bjornulf_SaveTmpVideo` · Menu `Bjornulf`

![💾📹 Save Video (tmp_api.mp4/mkv/webm) ⚠️💣 · wiring diagram](../docs-cn/art/node-068.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video_path` | `STRING` | Connected input |

This node can serve as a workflow output.

<a name="node-69"></a>

### 💾🔊 Save Audio (tmp\_api.wav/mp3) ⚠️💣

Workflow ID `Bjornulf_SaveTmpAudio` · Menu `Bjornulf`

![💾🔊 Save Audio (tmp_api.wav/mp3) ⚠️💣 · wiring diagram](../docs-cn/art/node-069.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `audio` | `AUDIO` | Audio |
| Optional | `audio_path` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-70"></a>

### 💾🖼 Save Image (exact path, exact name) ⚠️💣

Workflow ID `Bjornulf_SaveImagePath` · Menu `Bjornulf`

![💾🖼 Save Image (exact path, exact name) ⚠️💣 · wiring diagram](../docs-cn/art/node-070.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Connected input |
| Required | `path` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)
