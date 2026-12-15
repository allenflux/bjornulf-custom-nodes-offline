# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [📝👈 Model-Clip-Vae selector (🎲 or ♻ or ♻📑)](#node-81) | `Bjornulf_ModelClipVaeSelector` | 13 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📝👈🅰️ Line selector (🎲 or ♻ or ♻📑)](#node-82) | `Bjornulf_LineSelector` | 7 / 1 | `STRING` · `INT` |
| [📝🔪 Text split in 10](#node-83) | `Bjornulf_TextSplitin10` | 3 / 0 | `STRING` |
| [📝🔪 Text split in 5](#node-84) | `Bjornulf_TextSplitin5` | 3 / 0 | `STRING` |
| [📥 Load checkpoint FLUX Dev (+Download from CivitAi)](#node-85) | `Bjornulf_CivitAIModelSelectorFLUX_D` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint FLUX Schnell (+Download from CivitAi)](#node-86) | `Bjornulf_CivitAIModelSelectorFLUX_S` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint Pony (+Download from CivitAi)](#node-87) | `Bjornulf_CivitAIModelSelectorPony` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint SD1.5 (+Download from CivitAi)](#node-88) | `Bjornulf_CivitAIModelSelectorSD15` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint SDXL (+Download from CivitAi)](#node-89) | `Bjornulf_CivitAIModelSelectorSDXL` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load Text From Bjornulf Folder](#node-90) | `Bjornulf_LoadTextFromFolder` | 1 / 0 | `STRING` |

<a name="node-81"></a>

### 📝👈 Model-Clip-Vae selector (🎲 or ♻ or ♻📑)

Workflow ID `Bjornulf_ModelClipVaeSelector` · Menu `Bjornulf`

![📝👈 Model-Clip-Vae selector (🎲 or ♻ or ♻📑) · wiring diagram](../docs-cn/art/node-081.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_of_inputs` | `INT` | 2 to 10 |
| Required | `selected_number` | `INT` | 0 to 10 |
| Required | `model_1` | `MODEL` | Connected input |
| Required | `clip_1` | `CLIP` | Connected input |
| Required | `vae_1` | `VAE` | Connected input |
| Required | `model_2` | `MODEL` | Connected input |
| Required | `clip_2` | `CLIP` | Connected input |
| Required | `vae_2` | `VAE` | Connected input |
| Required | `RANDOM` | `BOOLEAN` | Boolean |
| Required | `LOOP` | `BOOLEAN` | Boolean |
| Required | `LOOP_SEQUENTIAL` | `BOOLEAN` | Boolean |
| Required | `jump` | `INT` | 1 to 10 |
| Required | `seed` | `INT` | Integer |
| Output 1 | `model` | `MODEL` | List |
| Output 2 | `clip` | `CLIP` | List |
| Output 3 | `vae` | `VAE` | List |
| Output 4 | `current_selection` | `INT` | Integer |

<a name="node-82"></a>

### 📝👈🅰️ Line selector (🎲 or ♻ or ♻📑)

Workflow ID `Bjornulf_LineSelector` · Menu `Bjornulf`

![📝👈🅰️ Line selector (🎲 or ♻ or ♻📑) · wiring diagram](../docs-cn/art/node-082.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `line_number` | `INT` | 0 to 99999 |
| Required | `RANDOM` | `BOOLEAN` | Boolean |
| Required | `LOOP` | `BOOLEAN` | Boolean |
| Required | `LOOP_SEQUENTIAL` | `BOOLEAN` | Boolean |
| Required | `jump` | `INT` | 1 to 100 |
| Required | `pick_random_variable` | `BOOLEAN` | Boolean |
| Optional | `variables` | `STRING` | Connected input |
| Output 1 | `text` | `STRING` | List |
| Output 2 | `remaining_cycles` | `INT` | Integer |
| Output 3 | `current_line` | `INT` | Integer |

<a name="node-83"></a>

### 📝🔪 Text split in 10

Workflow ID `Bjornulf_TextSplitin10` · Menu `Bjornulf`

![📝🔪 Text split in 10 · wiring diagram](../docs-cn/art/node-083.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_string` | `STRING` | Connected input |
| Required | `delimiter` | `STRING` | Text |
| Required | `ignore_before_equals` | `BOOLEAN` | Boolean |
| Output 1 | `part1` | `STRING` | Text |
| Output 2 | `part2` | `STRING` | Text |
| Output 3 | `part3` | `STRING` | Text |
| Output 4 | `part4` | `STRING` | Text |
| Output 5 | `part5` | `STRING` | Text |
| Output 6 | `part6` | `STRING` | Text |
| Output 7 | `part7` | `STRING` | Text |
| Output 8 | `part8` | `STRING` | Text |
| Output 9 | `part9` | `STRING` | Text |
| Output 10 | `part10` | `STRING` | Text |

<a name="node-84"></a>

### 📝🔪 Text split in 5

Workflow ID `Bjornulf_TextSplitin5` · Menu `Bjornulf`

![📝🔪 Text split in 5 · wiring diagram](../docs-cn/art/node-084.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_string` | `STRING` | Connected input |
| Required | `delimiter` | `STRING` | Text |
| Required | `ignore_before_equals` | `BOOLEAN` | Boolean |
| Output 1 | `part1` | `STRING` | Text |
| Output 2 | `part2` | `STRING` | Text |
| Output 3 | `part3` | `STRING` | Text |
| Output 4 | `part4` | `STRING` | Text |
| Output 5 | `part5` | `STRING` | Text |

<a name="node-85"></a>

### 📥 Load checkpoint FLUX Dev (+Download from CivitAi)

Workflow ID `Bjornulf_CivitAIModelSelectorFLUX_D` · Menu `Bjornulf`

![📥 Load checkpoint FLUX Dev (+Download from CivitAi) · wiring diagram](../docs-cn/art/node-085.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Required | `civitai_token` | `STRING` | Text |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `vae` | `VAE` | VAE |
| Output 4 | `name` | `STRING` | Text |
| Output 5 | `civitai_url` | `STRING` | Text |

<a name="node-86"></a>

### 📥 Load checkpoint FLUX Schnell (+Download from CivitAi)

Workflow ID `Bjornulf_CivitAIModelSelectorFLUX_S` · Menu `Bjornulf`

![📥 Load checkpoint FLUX Schnell (+Download from CivitAi) · wiring diagram](../docs-cn/art/node-086.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Required | `civitai_token` | `STRING` | Text |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `vae` | `VAE` | VAE |
| Output 4 | `name` | `STRING` | Text |
| Output 5 | `civitai_url` | `STRING` | Text |

<a name="node-87"></a>

### 📥 Load checkpoint Pony (+Download from CivitAi)

Workflow ID `Bjornulf_CivitAIModelSelectorPony` · Menu `Bjornulf`

![📥 Load checkpoint Pony (+Download from CivitAi) · wiring diagram](../docs-cn/art/node-087.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Required | `civitai_token` | `STRING` | Text |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `vae` | `VAE` | VAE |
| Output 4 | `name` | `STRING` | Text |
| Output 5 | `civitai_url` | `STRING` | Text |

<a name="node-88"></a>

### 📥 Load checkpoint SD1.5 (+Download from CivitAi)

Workflow ID `Bjornulf_CivitAIModelSelectorSD15` · Menu `Bjornulf`

![📥 Load checkpoint SD1.5 (+Download from CivitAi) · wiring diagram](../docs-cn/art/node-088.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Required | `civitai_token` | `STRING` | Text |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `vae` | `VAE` | VAE |
| Output 4 | `name` | `STRING` | Text |
| Output 5 | `civitai_url` | `STRING` | Text |

<a name="node-89"></a>

### 📥 Load checkpoint SDXL (+Download from CivitAi)

Workflow ID `Bjornulf_CivitAIModelSelectorSDXL` · Menu `Bjornulf`

![📥 Load checkpoint SDXL (+Download from CivitAi) · wiring diagram](../docs-cn/art/node-089.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Required | `civitai_token` | `STRING` | Text |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `vae` | `VAE` | VAE |
| Output 4 | `name` | `STRING` | Text |
| Output 5 | `civitai_url` | `STRING` | Text |

<a name="node-90"></a>

### 📥 Load Text From Bjornulf Folder

Workflow ID `Bjornulf_LoadTextFromFolder` · Menu `Bjornulf`

![📥 Load Text From Bjornulf Folder · wiring diagram](../docs-cn/art/node-090.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text_file` | `COMBO` | Dropdown |
| Output 1 | `text` | `STRING` | Text |
| Output 2 | `filename` | `STRING` | Text |
| Output 3 | `full_path` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)
