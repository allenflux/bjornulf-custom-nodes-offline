# Bjornulf Custom Nodes · 接线图册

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

![👺➜▢ Convert mask to rectangle (with Blur) · 接线图](art/node-061.svg)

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

![👺🔪 Largest Mask Only · 接线图](art/node-062.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `num_masks` | `INT` | 1 ～ 10 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-63"></a>

### 👾📝 Text Generator (Character Creature)

工作流标识 `Bjornulf_TextGeneratorCharacterCreature`　·　菜单 `Bjornulf`

![👾📝 Text Generator (Character Creature) · 接线图](art/node-063.svg)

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

![💃🕺📝 Text Generator (Character Pose) · 接线图](art/node-064.svg)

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

![💾 Huggingface Downloader · 接线图](art/node-065.svg)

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

![💾 Save Text · 接线图](art/node-066.svg)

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

![💾🅰️ Save Global Variables · 接线图](art/node-067.svg)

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

![💾📹 Save Video (tmp_api.mp4/mkv/webm) ⚠️💣 · 接线图](art/node-068.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video_path` | `STRING` | 接线输入 |

可作为工作流执行终点。

<a name="node-69"></a>

### 💾🔊 Save Audio (tmp\_api.wav/mp3) ⚠️💣

工作流标识 `Bjornulf_SaveTmpAudio`　·　菜单 `Bjornulf`

![💾🔊 Save Audio (tmp_api.wav/mp3) ⚠️💣 · 接线图](art/node-069.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `audio` | `AUDIO` | 音频 |
| 可选 | `audio_path` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-70"></a>

### 💾🖼 Save Image (exact path, exact name) ⚠️💣

工作流标识 `Bjornulf_SaveImagePath`　·　菜单 `Bjornulf`

![💾🖼 Save Image (exact path, exact name) ⚠️💣 · 接线图](art/node-070.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 接线输入 |
| 必填 | `path` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
