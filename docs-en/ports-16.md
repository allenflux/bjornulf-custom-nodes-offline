# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [☁🎨 API Image Generator (FalAI) 🎨☁](#node-151) | `Bjornulf_APIGenerateFalAI` | 6 / 0 | `IMAGE` · `STRING` |
| [☁🎨 API Image Generator (openai, gpt-image-1)](#node-152) | `Bjornulf_APIGenerateGPT4o` | 3 / 5 | `IMAGE` |
| [🧮 Basic Math](#node-153) | `Bjornulf_MathNode` | 2 / 0 | `FLOAT` · `INT` · `STRING` |
| [🔊▶ Audio Preview (Audio player)](#node-154) | `Bjornulf_AudioPreview` | 3 / 0 | Output node |
| [🔊▶ Play Audio](#node-155) | `Bjornulf_PlayAudio` | 1 / 2 | `*` |
| [🔪🖼 Horizontal Cut and Shift 🔼🔽](#node-156) | `Bjornulf_HorizontalCutAndShift` | 5 / 0 | `IMAGE` |
| [🖼👁 Preview (first) image](#node-157) | `Bjornulf_PreviewFirstImage` | 0 / 2 | Output node |
| [🖼📹🔨 Reassemble Image/Video Grid](#node-158) | `Bjornulf_ReassembleImageGrid` | 3 / 13 | `IMAGE` |
| [🖼📹🔪 Split Image/Video Grid](#node-159) | `Bjornulf_SplitImageGrid` | 4 / 0 | `IMAGE` · `INT` |
| [🖼 Upscale Image with Transparency (with model)](#node-160) | `Bjornulf_ImageUpscaleWithModelTransparency` | 2 / 0 | `IMAGE` |

<a name="node-151"></a>

### ☁🎨 API Image Generator (FalAI) 🎨☁

Workflow ID `Bjornulf_APIGenerateFalAI` · Menu `FalAI`

![☁🎨 API Image Generator (FalAI) 🎨☁ · wiring diagram](../docs-cn/art/node-151.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_token` | `STRING` | Text |
| Required | `model` | `COMBO` | Dropdown |
| Required | `prompt` | `STRING` | Text |
| Required | `number_of_images` | `INT` | 1 to 10 |
| Required | `seed` | `INT` | Integer |
| Required | `timeout` | `INT` | 60 to 1800 |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `generation_info` | `STRING` | Text |

<a name="node-152"></a>

### ☁🎨 API Image Generator (openai, gpt-image-1)

Workflow ID `Bjornulf_APIGenerateGPT4o` · Menu `OpenAI API`

![☁🎨 API Image Generator (openai, gpt-image-1) · wiring diagram](../docs-cn/art/node-152.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `prompt` | `STRING` | Text |
| Required | `size` | `COMBO` | Dropdown |
| Optional | `background` | `COMBO` | Dropdown |
| Optional | `moderation` | `COMBO` | Dropdown |
| Optional | `output_format` | `COMBO` | Dropdown |
| Optional | `quality` | `COMBO` | Dropdown |
| Optional | `n` | `INT` | 1 to 1 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-153"></a>

### 🧮 Basic Math

Workflow ID `Bjornulf_MathNode` · Menu `Utilities/Math`

![🧮 Basic Math · wiring diagram](../docs-cn/art/node-153.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `operation` | `COMBO` | Dropdown |
| Required | `num_inputs` | `INT` | 2 to 100 |
| Output 1 | `FLOAT` | `FLOAT` | Float |
| Output 2 | `INT` | `INT` | Integer |
| Output 3 | `STRING` | `STRING` | Text |

<a name="node-154"></a>

### 🔊▶ Audio Preview (Audio player)

Workflow ID `Bjornulf_AudioPreview` · Menu `audio`

![🔊▶ Audio Preview (Audio player) · wiring diagram](../docs-cn/art/node-154.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_path` | `STRING` | Text |
| Required | `autoplay` | `BOOLEAN` | Boolean |
| Required | `loop` | `BOOLEAN` | Boolean |

This node can serve as a workflow output.

<a name="node-155"></a>

### 🔊▶ Play Audio

Workflow ID `Bjornulf_PlayAudio` · Menu `audio`

![🔊▶ Play Audio · wiring diagram](../docs-cn/art/node-155.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anything` | `*` | Connected input |
| Optional | `AUDIO` | `AUDIO` | Connected input |
| Optional | `audio_path` | `STRING` | Text |
| Output 1 | `anything` | `*` | Wildcard |

<a name="node-156"></a>

### 🔪🖼 Horizontal Cut and Shift 🔼🔽

Workflow ID `Bjornulf_HorizontalCutAndShift` · Menu `image`

![🔪🖼 Horizontal Cut and Shift 🔼🔽 · wiring diagram](../docs-cn/art/node-156.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `X` | `INT` | 0 to 4096 |
| Required | `Y` | `INT` | 0 to 4096 |
| Required | `Z` | `INT` | 0 to 4096 |
| Required | `fill_color` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-157"></a>

### 🖼👁 Preview (first) image

Workflow ID `Bjornulf_PreviewFirstImage` · Menu `image`

![🖼👁 Preview (first) image · wiring diagram](../docs-cn/art/node-157.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `images` | `IMAGE` | Image batch |
| Optional | `path` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-158"></a>

### 🖼📹🔨 Reassemble Image/Video Grid

Workflow ID `Bjornulf_ReassembleImageGrid` · Menu `image`

![🖼📹🔨 Reassemble Image/Video Grid · wiring diagram](../docs-cn/art/node-158.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `original` | `IMAGE` | Image batch |
| Required | `rows` | `INT` | 1 to 10 |
| Required | `columns` | `INT` | 1 to 10 |
| Optional | `part_1` | `IMAGE` | Image batch |
| Optional | `part_2` | `IMAGE` | Image batch |
| Optional | `part_3` | `IMAGE` | Image batch |
| Optional | `part_4` | `IMAGE` | Image batch |
| Optional | `part_5` | `IMAGE` | Image batch |
| Optional | `part_6` | `IMAGE` | Image batch |
| Optional | `part_7` | `IMAGE` | Image batch |
| Optional | `part_8` | `IMAGE` | Image batch |
| Optional | `part_9` | `IMAGE` | Image batch |
| Optional | `MODIFIED_part` | `IMAGE` | Image batch |
| Optional | `MODIFIED_part_index` | `INT` | 0 to 9 |
| Optional | `reference_video_part_index` | `INT` | 0 to 9 |
| Optional | `auto_resize` | `BOOLEAN` | Boolean |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-159"></a>

### 🖼📹🔪 Split Image/Video Grid

Workflow ID `Bjornulf_SplitImageGrid` · Menu `image`

![🖼📹🔪 Split Image/Video Grid · wiring diagram](../docs-cn/art/node-159.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `rows` | `INT` | 1 to 9 |
| Required | `columns` | `INT` | 1 to 9 |
| Required | `MODIFIED_part_index` | `INT` | 1 to 9 |
| Output 1 | `part_1` | `IMAGE` | Image batch |
| Output 2 | `part_2` | `IMAGE` | Image batch |
| Output 3 | `part_3` | `IMAGE` | Image batch |
| Output 4 | `part_4` | `IMAGE` | Image batch |
| Output 5 | `part_5` | `IMAGE` | Image batch |
| Output 6 | `part_6` | `IMAGE` | Image batch |
| Output 7 | `part_7` | `IMAGE` | Image batch |
| Output 8 | `part_8` | `IMAGE` | Image batch |
| Output 9 | `part_9` | `IMAGE` | Image batch |
| Output 10 | `rows` | `INT` | Integer |
| Output 11 | `columns` | `INT` | Integer |
| Output 12 | `MODIFIED_part` | `IMAGE` | Image batch |
| Output 13 | `MODIFIED_part_index` | `INT` | Integer |

<a name="node-160"></a>

### 🖼 Upscale Image with Transparency (with model)

Workflow ID `Bjornulf_ImageUpscaleWithModelTransparency` · Menu `image/upscaling`

![🖼 Upscale Image with Transparency (with model) · wiring diagram](../docs-cn/art/node-160.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `upscale_model` | `UPSCALE_MODEL` | — |
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)
