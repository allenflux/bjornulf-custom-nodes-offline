# Bjornulf Custom Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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
| [🖼💬 Save image for Bjornulf LobeChat](#node-130) | `Bjornulf_SaveBjornulfLobeChat` | 1 / 0 | 执行终点 |

<a name="node-121"></a>

### 🔧👨‍🔧📝 Text Generator (Object for Character)

工作流标识 `Bjornulf_TextGeneratorCharacterObject`　·　菜单 `Bjornulf`

![🔧👨‍🔧📝 Text Generator (Object for Character) · 接线图](art/node-121.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `object_selection` | `COMBO` | 下拉选项 |
| 必填 | `custom_object` | `STRING` | 文本 |
| 必填 | `CUSTOM_PROMPT_PREFIX` | `STRING` | 文本 |
| 必填 | `CUSTOM_PROMPT_SUFFIX` | `STRING` | 文本 |
| 可选 | `add_GEN_OBJECT` | `GEN_OBJECT,STRING` | — |
| 输出 1 | `GEN_OBJECT` | `GEN_OBJECT,STRING` | — |

<a name="node-122"></a>

### 🔮 OpenAI Vision Node

工作流标识 `Bjornulf_OpenAIVisionNode`　·　菜单 `Bjornulf`

![🔮 OpenAI Vision Node · 接线图](art/node-122.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `api_key` | `STRING` | 文本 |
| 输出 1 | `analysis` | `STRING` | 文本 |

<a name="node-123"></a>

### 🖼+🖼 Stack two images (Background+Overlay alpha)

工作流标识 `Bjornulf_CombineBackgroundOverlay`　·　菜单 `Bjornulf`

![🖼+🖼 Stack two images (Background+Overlay alpha) · 接线图](art/node-123.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background` | `IMAGE` | 图像批次 |
| 必填 | `overlay` | `IMAGE` | 图像批次 |
| 必填 | `horizontal_position` | `FLOAT` | -50 ～ 150 |
| 必填 | `vertical_position` | `FLOAT` | -50 ～ 150 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-124"></a>

### 🖼✂ Cut Image with Mask

工作流标识 `Bjornulf_ImageMaskCutter`　·　菜单 `Bjornulf`

![🖼✂ Cut Image with Mask · 接线图](art/node-124.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-125"></a>

### 🖼➜📹 images to video (FFMPEG Save Video)

工作流标识 `Bjornulf_imagesToVideo`　·　菜单 `Bjornulf`

![🖼➜📹 images to video (FFMPEG Save Video) · 接线图](art/node-125.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `fps` | `FLOAT` | 1 ～ 120 |
| 必填 | `name_prefix` | `STRING` | 文本 |
| 必填 | `use_python_ffmpeg` | `BOOLEAN` | 布尔值 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 可选 | `audio_path` | `STRING` | 接线输入 |
| 可选 | `FFMPEG_CONFIG_JSON` | `STRING` | 接线输入 |
| 输出 1 | `comment` | `STRING` | 文本 |
| 输出 2 | `ffmpeg_command` | `STRING` | 文本 |
| 输出 3 | `video_path` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-126"></a>

### 🖼➜📹 Images to Video path (tmp video) (FFmpeg)

工作流标识 `Bjornulf_ImagesListToVideo`　·　菜单 `Bjornulf`

![🖼➜📹 Images to Video path (tmp video) (FFmpeg) · 接线图](art/node-126.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `fps` | `FLOAT` | 1 ～ 120 |
| 可选 | `audio_path` | `STRING` | 接线输入 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 可选 | `FFMPEG_CONFIG_JSON` | `STRING` | 接线输入 |
| 输出 1 | `video_path` | `STRING` | 文本 |

<a name="node-127"></a>

### 🖼➜🔲 Image to grayscale (black &amp; white)

工作流标识 `Bjornulf_GrayscaleTransform`　·　菜单 `Bjornulf`

![🖼➜🔲 Image to grayscale (black & white) · 接线图](art/node-127.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `preserve_alpha` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-128"></a>

### 🖼👁 Preview 1-4 images (compare)

工作流标识 `Bjornulf_FourImageViewer`　·　菜单 `Bjornulf`

![🖼👁 Preview 1-4 images (compare) · 接线图](art/node-128.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `image_1` | `IMAGE` | 图像批次 |
| 可选 | `image_2` | `IMAGE` | 图像批次 |
| 可选 | `image_3` | `IMAGE` | 图像批次 |
| 可选 | `image_4` | `IMAGE` | 图像批次 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-129"></a>

### 🖼👈 Select an Image, Pick

工作流标识 `Bjornulf_SelectImageFromList`　·　菜单 `Bjornulf`

![🖼👈 Select an Image, Pick · 接线图](art/node-129.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `all_images` | `IMAGE` | 图像批次 |
| 必填 | `selection` | `INT` | -999999 ～ 999999 |
| 输出 1 | `selected_image` | `IMAGE` | 图像批次 |

<a name="node-130"></a>

### 🖼💬 Save image for Bjornulf LobeChat

工作流标识 `Bjornulf_SaveBjornulfLobeChat`　·　菜单 `Bjornulf`

![🖼💬 Save image for Bjornulf LobeChat · 接线图](art/node-130.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 接线输入 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)
