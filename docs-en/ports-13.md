# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧👨‍🔧📝 Text Generator (Object for Character)](#node-121) | `Bjornulf_TextGeneratorCharacterObject` | 4 / 1 | `GEN_OBJECT,STRING` |
| [🔮 OpenAI Vision Node](#node-122) | `Bjornulf_OpenAIVisionNode` | 4 / 0 | `STRING` |
| [🖼+🖼 Stack two images (Background+Overlay alpha)](#node-123) | `Bjornulf_CombineBackgroundOverlay` | 4 / 1 | `IMAGE` · `MASK` |
| [🖼✂ Cut Image with Mask](#node-124) | `Bjornulf_ImageMaskCutter` | 2 / 0 | `IMAGE` |
| [🖼➜📹 images to video (FFMPEG Save Video)](#node-125) | `Bjornulf_imagesToVideo` | 4 / 3 | `STRING` |
| [🖼➜📹 Images to Video path (tmp video) (FFmpeg)](#node-126) | `Bjornulf_ImagesListToVideo` | 2 / 3 | `STRING` |
| [🖼➜🔲 Image to grayscale (black &amp; white)](#node-127) | `Bjornulf_GrayscaleTransform` | 2 / 0 | `IMAGE` |
| [🖼👁 Preview 1-4 images (compare)](#node-128) | `Bjornulf_FourImageViewer` | 0 / 4 | `IMAGE` |
| [🖼👈 Select an Image, Pick](#node-129) | `Bjornulf_SelectImageFromList` | 2 / 0 | `IMAGE` |
| [🖼💬 Save image for Bjornulf LobeChat](#node-130) | `Bjornulf_SaveBjornulfLobeChat` | 1 / 0 | Output node |

<a name="node-121"></a>

### 🔧👨‍🔧📝 Text Generator (Object for Character)

Workflow ID `Bjornulf_TextGeneratorCharacterObject` · Menu `Bjornulf`

![🔧👨‍🔧📝 Text Generator (Object for Character) · wiring diagram](../docs-cn/art/node-121.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `object_selection` | `COMBO` | Dropdown |
| Required | `custom_object` | `STRING` | Text |
| Required | `CUSTOM_PROMPT_PREFIX` | `STRING` | Text |
| Required | `CUSTOM_PROMPT_SUFFIX` | `STRING` | Text |
| Optional | `add_GEN_OBJECT` | `GEN_OBJECT,STRING` | — |
| Output 1 | `GEN_OBJECT` | `GEN_OBJECT,STRING` | — |

<a name="node-122"></a>

### 🔮 OpenAI Vision Node

Workflow ID `Bjornulf_OpenAIVisionNode` · Menu `Bjornulf`

![🔮 OpenAI Vision Node · wiring diagram](../docs-cn/art/node-122.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `prompt` | `STRING` | Text |
| Required | `model` | `COMBO` | Dropdown |
| Required | `api_key` | `STRING` | Text |
| Output 1 | `analysis` | `STRING` | Text |

<a name="node-123"></a>

### 🖼+🖼 Stack two images (Background+Overlay alpha)

Workflow ID `Bjornulf_CombineBackgroundOverlay` · Menu `Bjornulf`

![🖼+🖼 Stack two images (Background+Overlay alpha) · wiring diagram](../docs-cn/art/node-123.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background` | `IMAGE` | Image batch |
| Required | `overlay` | `IMAGE` | Image batch |
| Required | `horizontal_position` | `FLOAT` | -50 to 150 |
| Required | `vertical_position` | `FLOAT` | -50 to 150 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-124"></a>

### 🖼✂ Cut Image with Mask

Workflow ID `Bjornulf_ImageMaskCutter` · Menu `Bjornulf`

![🖼✂ Cut Image with Mask · wiring diagram](../docs-cn/art/node-124.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-125"></a>

### 🖼➜📹 images to video (FFMPEG Save Video)

Workflow ID `Bjornulf_imagesToVideo` · Menu `Bjornulf`

![🖼➜📹 images to video (FFMPEG Save Video) · wiring diagram](../docs-cn/art/node-125.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `fps` | `FLOAT` | 1 to 120 |
| Required | `name_prefix` | `STRING` | Text |
| Required | `use_python_ffmpeg` | `BOOLEAN` | Boolean |
| Optional | `audio` | `AUDIO` | Audio |
| Optional | `audio_path` | `STRING` | Connected input |
| Optional | `FFMPEG_CONFIG_JSON` | `STRING` | Connected input |
| Output 1 | `comment` | `STRING` | Text |
| Output 2 | `ffmpeg_command` | `STRING` | Text |
| Output 3 | `video_path` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-126"></a>

### 🖼➜📹 Images to Video path (tmp video) (FFmpeg)

Workflow ID `Bjornulf_ImagesListToVideo` · Menu `Bjornulf`

![🖼➜📹 Images to Video path (tmp video) (FFmpeg) · wiring diagram](../docs-cn/art/node-126.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `fps` | `FLOAT` | 1 to 120 |
| Optional | `audio_path` | `STRING` | Connected input |
| Optional | `audio` | `AUDIO` | Audio |
| Optional | `FFMPEG_CONFIG_JSON` | `STRING` | Connected input |
| Output 1 | `video_path` | `STRING` | Text |

<a name="node-127"></a>

### 🖼➜🔲 Image to grayscale (black &amp; white)

Workflow ID `Bjornulf_GrayscaleTransform` · Menu `Bjornulf`

![🖼➜🔲 Image to grayscale (black & white) · wiring diagram](../docs-cn/art/node-127.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `preserve_alpha` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-128"></a>

### 🖼👁 Preview 1-4 images (compare)

Workflow ID `Bjornulf_FourImageViewer` · Menu `Bjornulf`

![🖼👁 Preview 1-4 images (compare) · wiring diagram](../docs-cn/art/node-128.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `image_1` | `IMAGE` | Image batch |
| Optional | `image_2` | `IMAGE` | Image batch |
| Optional | `image_3` | `IMAGE` | Image batch |
| Optional | `image_4` | `IMAGE` | Image batch |
| Output 1 | `images` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-129"></a>

### 🖼👈 Select an Image, Pick

Workflow ID `Bjornulf_SelectImageFromList` · Menu `Bjornulf`

![🖼👈 Select an Image, Pick · wiring diagram](../docs-cn/art/node-129.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `all_images` | `IMAGE` | Image batch |
| Required | `selection` | `INT` | -999999 to 999999 |
| Output 1 | `selected_image` | `IMAGE` | Image batch |

<a name="node-130"></a>

### 🖼💬 Save image for Bjornulf LobeChat

Workflow ID `Bjornulf_SaveBjornulfLobeChat` · Menu `Bjornulf`

![🖼💬 Save image for Bjornulf LobeChat · wiring diagram](../docs-cn/art/node-130.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Connected input |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)
