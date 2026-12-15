# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [📥 Load Text From Path](#node-91) | `Bjornulf_LoadTextFromPath` | 1 / 0 | `STRING` |
| [📥🅰️ Load Global Variables](#node-92) | `Bjornulf_LoadGlobalVariables` | 1 / 3 | `STRING` |
| [📥👑 Load Lora Pony (+Download from CivitAi)](#node-93) | `Bjornulf_CivitAILoraSelectorPONY` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥👑 Load Lora SD1.5 (+Download from CivitAi)](#node-94) | `Bjornulf_CivitAILoraSelectorSD15` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥👑 Load Lora SDXL (+Download from CivitAi)](#node-95) | `Bjornulf_CivitAILoraSelectorSDXL` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥👑 Load Lora with Path](#node-96) | `Bjornulf_LoaderLoraWithPath` | 4 / 1 | `MODEL` · `CLIP` · `STRING` |
| [📥👑📹 Load Lora Hunyuan Video (+Download from CivitAi)](#node-97) | `Bjornulf_CivitAILoraSelectorHunyuan` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥🖼 Load Image with Transparency From Path](#node-98) | `Bjornulf_LoadImageWithTransparencyFromPath` | 1 / 0 | `IMAGE` · `MASK` · `STRING` |
| [📥🖼 Load Image with Transparency ▢](#node-99) | `Bjornulf_LoadImageWithTransparency` | 1 / 0 | `IMAGE` · `MASK` · `STRING` |
| [📥🖼📂 Load Images from output folder](#node-100) | `Bjornulf_LoadImagesFromSelectedFolder` | 1 / 0 | `IMAGE` |

<a name="node-91"></a>

### 📥 Load Text From Path

Workflow ID `Bjornulf_LoadTextFromPath` · Menu `Bjornulf`

![📥 Load Text From Path · wiring diagram](../docs-cn/art/node-091.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `file_path` | `STRING` | Text |
| Output 1 | `text` | `STRING` | Text |
| Output 2 | `filename` | `STRING` | Text |
| Output 3 | `full_path` | `STRING` | Text |

<a name="node-92"></a>

### 📥🅰️ Load Global Variables

Workflow ID `Bjornulf_LoadGlobalVariables` · Menu `Bjornulf`

![📥🅰️ Load Global Variables · wiring diagram](../docs-cn/art/node-092.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Optional | `filename` | `STRING` | Text |
| Optional | `file_list` | `COMBO` | Dropdown |
| Optional | `connect_to_workflow` | `*` | Connected input |
| Output 1 | `variables` | `STRING` | Text |

<a name="node-93"></a>

### 📥👑 Load Lora Pony (+Download from CivitAi)

Workflow ID `Bjornulf_CivitAILoraSelectorPONY` · Menu `Bjornulf`

![📥👑 Load Lora Pony (+Download from CivitAi) · wiring diagram](../docs-cn/art/node-093.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `strength_model` | `FLOAT` | -20.0 to 20.0 |
| Required | `strength_clip` | `FLOAT` | -20.0 to 20.0 |
| Required | `civitai_token` | `STRING` | Text |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `name` | `STRING` | Text |
| Output 4 | `civitai_url` | `STRING` | Text |
| Output 5 | `trigger_words` | `STRING` | Text |

<a name="node-94"></a>

### 📥👑 Load Lora SD1.5 (+Download from CivitAi)

Workflow ID `Bjornulf_CivitAILoraSelectorSD15` · Menu `Bjornulf`

![📥👑 Load Lora SD1.5 (+Download from CivitAi) · wiring diagram](../docs-cn/art/node-094.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `strength_model` | `FLOAT` | -20.0 to 20.0 |
| Required | `strength_clip` | `FLOAT` | -20.0 to 20.0 |
| Required | `civitai_token` | `STRING` | Text |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `name` | `STRING` | Text |
| Output 4 | `civitai_url` | `STRING` | Text |
| Output 5 | `trigger_words` | `STRING` | Text |

<a name="node-95"></a>

### 📥👑 Load Lora SDXL (+Download from CivitAi)

Workflow ID `Bjornulf_CivitAILoraSelectorSDXL` · Menu `Bjornulf`

![📥👑 Load Lora SDXL (+Download from CivitAi) · wiring diagram](../docs-cn/art/node-095.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `strength_model` | `FLOAT` | -20.0 to 20.0 |
| Required | `strength_clip` | `FLOAT` | -20.0 to 20.0 |
| Required | `civitai_token` | `STRING` | Text |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `name` | `STRING` | Text |
| Output 4 | `civitai_url` | `STRING` | Text |
| Output 5 | `trigger_words` | `STRING` | Text |

<a name="node-96"></a>

### 📥👑 Load Lora with Path

Workflow ID `Bjornulf_LoaderLoraWithPath` · Menu `Bjornulf`

![📥👑 Load Lora with Path · wiring diagram](../docs-cn/art/node-096.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `lora_path` | `STRING` | Text |
| Required | `strength_model` | `FLOAT` | -100.0 to 100.0 |
| Required | `strength_clip` | `FLOAT` | -100.0 to 100.0 |
| Optional | `clip` | `CLIP` | Text encoder |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |
| Output 3 | `STRING` | `STRING` | Text |

<a name="node-97"></a>

### 📥👑📹 Load Lora Hunyuan Video (+Download from CivitAi)

Workflow ID `Bjornulf_CivitAILoraSelectorHunyuan` · Menu `Bjornulf`

![📥👑📹 Load Lora Hunyuan Video (+Download from CivitAi) · wiring diagram](../docs-cn/art/node-097.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `strength_model` | `FLOAT` | -20.0 to 20.0 |
| Required | `strength_clip` | `FLOAT` | -20.0 to 20.0 |
| Required | `civitai_token` | `STRING` | Text |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `name` | `STRING` | Text |
| Output 4 | `civitai_url` | `STRING` | Text |
| Output 5 | `trigger_words` | `STRING` | Text |

<a name="node-98"></a>

### 📥🖼 Load Image with Transparency From Path

Workflow ID `Bjornulf_LoadImageWithTransparencyFromPath` · Menu `Bjornulf`

![📥🖼 Load Image with Transparency From Path · wiring diagram](../docs-cn/art/node-098.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_path` | `STRING` | Text |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `image_path` | `STRING` | Text |

<a name="node-99"></a>

### 📥🖼 Load Image with Transparency ▢

Workflow ID `Bjornulf_LoadImageWithTransparency` · Menu `Bjornulf`

![📥🖼 Load Image with Transparency ▢ · wiring diagram](../docs-cn/art/node-099.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `image_path` | `STRING` | Text |

<a name="node-100"></a>

### 📥🖼📂 Load Images from output folder

Workflow ID `Bjornulf_LoadImagesFromSelectedFolder` · Menu `Bjornulf`

![📥🖼📂 Load Images from output folder · wiring diagram](../docs-cn/art/node-100.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `selected_folder` | `COMBO` | Dropdown |
| Output 1 | `Images resolution 1` | `IMAGE` | Image batch |
| Output 2 | `Images resolution 2` | `IMAGE` | Image batch |
| Output 3 | `Images resolution 3` | `IMAGE` | Image batch |
| Output 4 | `Images resolution 4` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)
