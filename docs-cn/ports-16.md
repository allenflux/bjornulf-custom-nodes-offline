# Bjornulf Custom Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [☁🎨 API Image Generator (FalAI) 🎨☁](#node-151) | `Bjornulf_APIGenerateFalAI` | 6 / 0 | `IMAGE` · `STRING` |
| [☁🎨 API Image Generator (openai, gpt-image-1)](#node-152) | `Bjornulf_APIGenerateGPT4o` | 3 / 5 | `IMAGE` |
| [🧮 Basic Math](#node-153) | `Bjornulf_MathNode` | 2 / 0 | `FLOAT` · `INT` · `STRING` |
| [🔊▶ Audio Preview (Audio player)](#node-154) | `Bjornulf_AudioPreview` | 3 / 0 | 执行终点 |
| [🔊▶ Play Audio](#node-155) | `Bjornulf_PlayAudio` | 1 / 2 | `*` |
| [🔪🖼 Horizontal Cut and Shift 🔼🔽](#node-156) | `Bjornulf_HorizontalCutAndShift` | 5 / 0 | `IMAGE` |
| [🖼👁 Preview (first) image](#node-157) | `Bjornulf_PreviewFirstImage` | 0 / 2 | 执行终点 |
| [🖼📹🔨 Reassemble Image/Video Grid](#node-158) | `Bjornulf_ReassembleImageGrid` | 3 / 13 | `IMAGE` |
| [🖼📹🔪 Split Image/Video Grid](#node-159) | `Bjornulf_SplitImageGrid` | 4 / 0 | `IMAGE` · `INT` |
| [🖼 Upscale Image with Transparency (with model)](#node-160) | `Bjornulf_ImageUpscaleWithModelTransparency` | 2 / 0 | `IMAGE` |

<a name="node-151"></a>

### ☁🎨 API Image Generator (FalAI) 🎨☁

工作流标识 `Bjornulf_APIGenerateFalAI`　·　菜单 `FalAI`

![☁🎨 API Image Generator (FalAI) 🎨☁ · 接线图](art/node-151.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_token` | `STRING` | 文本 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `number_of_images` | `INT` | 1 ～ 10 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `timeout` | `INT` | 60 ～ 1800 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `generation_info` | `STRING` | 文本 |

<a name="node-152"></a>

### ☁🎨 API Image Generator (openai, gpt-image-1)

工作流标识 `Bjornulf_APIGenerateGPT4o`　·　菜单 `OpenAI API`

![☁🎨 API Image Generator (openai, gpt-image-1) · 接线图](art/node-152.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `size` | `COMBO` | 下拉选项 |
| 可选 | `background` | `COMBO` | 下拉选项 |
| 可选 | `moderation` | `COMBO` | 下拉选项 |
| 可选 | `output_format` | `COMBO` | 下拉选项 |
| 可选 | `quality` | `COMBO` | 下拉选项 |
| 可选 | `n` | `INT` | 1 ～ 1 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-153"></a>

### 🧮 Basic Math

工作流标识 `Bjornulf_MathNode`　·　菜单 `Utilities/Math`

![🧮 Basic Math · 接线图](art/node-153.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `operation` | `COMBO` | 下拉选项 |
| 必填 | `num_inputs` | `INT` | 2 ～ 100 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 2 | `INT` | `INT` | 整数 |
| 输出 3 | `STRING` | `STRING` | 文本 |

<a name="node-154"></a>

### 🔊▶ Audio Preview (Audio player)

工作流标识 `Bjornulf_AudioPreview`　·　菜单 `audio`

![🔊▶ Audio Preview (Audio player) · 接线图](art/node-154.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_path` | `STRING` | 文本 |
| 必填 | `autoplay` | `BOOLEAN` | 布尔值 |
| 必填 | `loop` | `BOOLEAN` | 布尔值 |

可作为工作流执行终点。

<a name="node-155"></a>

### 🔊▶ Play Audio

工作流标识 `Bjornulf_PlayAudio`　·　菜单 `audio`

![🔊▶ Play Audio · 接线图](art/node-155.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anything` | `*` | 接线输入 |
| 可选 | `AUDIO` | `AUDIO` | 接线输入 |
| 可选 | `audio_path` | `STRING` | 文本 |
| 输出 1 | `anything` | `*` | 通配类型 |

<a name="node-156"></a>

### 🔪🖼 Horizontal Cut and Shift 🔼🔽

工作流标识 `Bjornulf_HorizontalCutAndShift`　·　菜单 `image`

![🔪🖼 Horizontal Cut and Shift 🔼🔽 · 接线图](art/node-156.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `X` | `INT` | 0 ～ 4096 |
| 必填 | `Y` | `INT` | 0 ～ 4096 |
| 必填 | `Z` | `INT` | 0 ～ 4096 |
| 必填 | `fill_color` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-157"></a>

### 🖼👁 Preview (first) image

工作流标识 `Bjornulf_PreviewFirstImage`　·　菜单 `image`

![🖼👁 Preview (first) image · 接线图](art/node-157.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `images` | `IMAGE` | 图像批次 |
| 可选 | `path` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-158"></a>

### 🖼📹🔨 Reassemble Image/Video Grid

工作流标识 `Bjornulf_ReassembleImageGrid`　·　菜单 `image`

![🖼📹🔨 Reassemble Image/Video Grid · 接线图](art/node-158.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original` | `IMAGE` | 图像批次 |
| 必填 | `rows` | `INT` | 1 ～ 10 |
| 必填 | `columns` | `INT` | 1 ～ 10 |
| 可选 | `part_1` | `IMAGE` | 图像批次 |
| 可选 | `part_2` | `IMAGE` | 图像批次 |
| 可选 | `part_3` | `IMAGE` | 图像批次 |
| 可选 | `part_4` | `IMAGE` | 图像批次 |
| 可选 | `part_5` | `IMAGE` | 图像批次 |
| 可选 | `part_6` | `IMAGE` | 图像批次 |
| 可选 | `part_7` | `IMAGE` | 图像批次 |
| 可选 | `part_8` | `IMAGE` | 图像批次 |
| 可选 | `part_9` | `IMAGE` | 图像批次 |
| 可选 | `MODIFIED_part` | `IMAGE` | 图像批次 |
| 可选 | `MODIFIED_part_index` | `INT` | 0 ～ 9 |
| 可选 | `reference_video_part_index` | `INT` | 0 ～ 9 |
| 可选 | `auto_resize` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-159"></a>

### 🖼📹🔪 Split Image/Video Grid

工作流标识 `Bjornulf_SplitImageGrid`　·　菜单 `image`

![🖼📹🔪 Split Image/Video Grid · 接线图](art/node-159.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `rows` | `INT` | 1 ～ 9 |
| 必填 | `columns` | `INT` | 1 ～ 9 |
| 必填 | `MODIFIED_part_index` | `INT` | 1 ～ 9 |
| 输出 1 | `part_1` | `IMAGE` | 图像批次 |
| 输出 2 | `part_2` | `IMAGE` | 图像批次 |
| 输出 3 | `part_3` | `IMAGE` | 图像批次 |
| 输出 4 | `part_4` | `IMAGE` | 图像批次 |
| 输出 5 | `part_5` | `IMAGE` | 图像批次 |
| 输出 6 | `part_6` | `IMAGE` | 图像批次 |
| 输出 7 | `part_7` | `IMAGE` | 图像批次 |
| 输出 8 | `part_8` | `IMAGE` | 图像批次 |
| 输出 9 | `part_9` | `IMAGE` | 图像批次 |
| 输出 10 | `rows` | `INT` | 整数 |
| 输出 11 | `columns` | `INT` | 整数 |
| 输出 12 | `MODIFIED_part` | `IMAGE` | 图像批次 |
| 输出 13 | `MODIFIED_part_index` | `INT` | 整数 |

<a name="node-160"></a>

### 🖼 Upscale Image with Transparency (with model)

工作流标识 `Bjornulf_ImageUpscaleWithModelTransparency`　·　菜单 `image/upscaling`

![🖼 Upscale Image with Transparency (with model) · 接线图](art/node-160.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `upscale_model` | `UPSCALE_MODEL` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)
