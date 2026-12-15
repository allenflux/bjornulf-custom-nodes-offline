# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🎨📝 Text Generator (Style)](#node-41) | `Bjornulf_TextGeneratorStyle` | 8 / 0 | `GEN_STYLE,STRING` |
| [🎲 Random (Model+Clip+Vae)](#node-42) | `Bjornulf_RandomModelClipVae` | 8 / 0 | `MODEL` · `CLIP` · `VAE` |
| [🎲 Random (Texts)](#node-43) | `Bjornulf_RandomTexts` | 3 / 0 | `STRING` |
| [🎲 Random Float](#node-44) | `Bjornulf_RandomFloatNode` | 3 / 0 | `FLOAT` · `STRING` |
| [🎲 Random Integer](#node-45) | `Bjornulf_RandomIntNode` | 3 / 0 | `INT` · `STRING` |
| [🎲 Random line from input](#node-46) | `Bjornulf_RandomLineFromInput` | 2 / 0 | `STRING` |
| [🎲 Random Load checkpoint (Model Selector)](#node-47) | `Bjornulf_RandomModelSelector` | 1 / 11 | `MODEL` · `CLIP` · `VAE` … |
| [🎲👑 Random Lora Selector](#node-48) | `Bjornulf_RandomLoraSelector` | 5 / 11 | `MODEL` · `CLIP` · `STRING` |
| [🎲🖼 Random Image](#node-49) | `Bjornulf_RandomImage` | 1 / 0 | `IMAGE` |
| [👁 Show (Float)](#node-50) | `Bjornulf_ShowFloat` | 1 / 0 | Output node |

<a name="node-41"></a>

### 🎨📝 Text Generator (Style)

Workflow ID `Bjornulf_TextGeneratorStyle` · Menu `Bjornulf`

![🎨📝 Text Generator (Style) · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `category` | `COMBO` | Dropdown |
| Required | `style` | `COMBO` | Dropdown |
| Required | `color_palette` | `COMBO` | Dropdown |
| Required | `lighting_type` | `COMBO` | Dropdown |
| Required | `mood` | `COMBO` | Dropdown |
| Required | `ambiance` | `COMBO` | Dropdown |
| Required | `CUSTOM_PROMPT` | `STRING` | Text |
| Required | `seed` | `INT` | Integer |
| Output 1 | `GEN_STYLE` | `GEN_STYLE,STRING` | — |

<a name="node-42"></a>

### 🎲 Random (Model+Clip+Vae)

Workflow ID `Bjornulf_RandomModelClipVae` · Menu `Bjornulf`

![🎲 Random (Model+Clip+Vae) · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_of_inputs` | `INT` | 2 to 10 |
| Required | `model_1` | `MODEL` | Connected input |
| Required | `clip_1` | `CLIP` | Connected input |
| Required | `vae_1` | `VAE` | Connected input |
| Required | `model_2` | `MODEL` | Connected input |
| Required | `clip_2` | `CLIP` | Connected input |
| Required | `vae_2` | `VAE` | Connected input |
| Required | `seed` | `INT` | Integer |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |
| Output 3 | `VAE` | `VAE` | VAE |

<a name="node-43"></a>

### 🎲 Random (Texts)

Workflow ID `Bjornulf_RandomTexts` · Menu `Bjornulf`

![🎲 Random (Texts) · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_of_inputs` | `INT` | 2 to 30 |
| Required | `number_of_random` | `INT` | 1 to 30 |
| Required | `seed` | `INT` | Integer |
| Output 1 | `STRING` | `STRING` | List |

<a name="node-44"></a>

### 🎲 Random Float

Workflow ID `Bjornulf_RandomFloatNode` · Menu `Bjornulf`

![🎲 Random Float · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `min_value` | `FLOAT` | Float |
| Required | `max_value` | `FLOAT` | Float |
| Required | `seed` | `INT` | Integer |
| Output 1 | `FLOAT` | `FLOAT` | Float |
| Output 2 | `STRING` | `STRING` | Text |

<a name="node-45"></a>

### 🎲 Random Integer

Workflow ID `Bjornulf_RandomIntNode` · Menu `Bjornulf`

![🎲 Random Integer · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `min_value` | `INT` | Integer |
| Required | `max_value` | `INT` | Integer |
| Required | `seed` | `INT` | Integer |
| Output 1 | `INT` | `INT` | Integer |
| Output 2 | `STRING` | `STRING` | Text |

<a name="node-46"></a>

### 🎲 Random line from input

Workflow ID `Bjornulf_RandomLineFromInput` · Menu `Bjornulf`

![🎲 Random line from input · wiring diagram](../docs-cn/art/node-046.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `seed` | `INT` | Integer |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-47"></a>

### 🎲 Random Load checkpoint (Model Selector)

Workflow ID `Bjornulf_RandomModelSelector` · Menu `Bjornulf`

![🎲 Random Load checkpoint (Model Selector) · wiring diagram](../docs-cn/art/node-047.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_of_models` | `INT` | 1 to 20 |
| Optional | `model_1` | `COMBO` | Dropdown |
| Optional | `model_2` | `COMBO` | Dropdown |
| Optional | `model_3` | `COMBO` | Dropdown |
| Optional | `model_4` | `COMBO` | Dropdown |
| Optional | `model_5` | `COMBO` | Dropdown |
| Optional | `model_6` | `COMBO` | Dropdown |
| Optional | `model_7` | `COMBO` | Dropdown |
| Optional | `model_8` | `COMBO` | Dropdown |
| Optional | `model_9` | `COMBO` | Dropdown |
| Optional | `model_10` | `COMBO` | Dropdown |
| Optional | `seed` | `INT` | Integer |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `vae` | `VAE` | VAE |
| Output 4 | `model_path` | `STRING` | Text |
| Output 5 | `model_name` | `STRING` | Text |
| Output 6 | `model_folder` | `STRING` | Text |

<a name="node-48"></a>

### 🎲👑 Random Lora Selector

Workflow ID `Bjornulf_RandomLoraSelector` · Menu `Bjornulf`

![🎲👑 Random Lora Selector · wiring diagram](../docs-cn/art/node-048.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_of_loras` | `INT` | 1 to 20 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `strength_model` | `FLOAT` | -100.0 to 100.0 |
| Required | `strength_clip` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_1` | `COMBO` | Dropdown |
| Optional | `lora_2` | `COMBO` | Dropdown |
| Optional | `lora_3` | `COMBO` | Dropdown |
| Optional | `lora_4` | `COMBO` | Dropdown |
| Optional | `lora_5` | `COMBO` | Dropdown |
| Optional | `lora_6` | `COMBO` | Dropdown |
| Optional | `lora_7` | `COMBO` | Dropdown |
| Optional | `lora_8` | `COMBO` | Dropdown |
| Optional | `lora_9` | `COMBO` | Dropdown |
| Optional | `lora_10` | `COMBO` | Dropdown |
| Optional | `seed` | `INT` | Integer |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `lora_path` | `STRING` | Text |
| Output 4 | `lora_name` | `STRING` | Text |
| Output 5 | `lora_folder` | `STRING` | Text |

<a name="node-49"></a>

### 🎲🖼 Random Image

Workflow ID `Bjornulf_RandomImage` · Menu `Bjornulf`

![🎲🖼 Random Image · wiring diagram](../docs-cn/art/node-049.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_of_images` | `INT` | 1 to 10 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-50"></a>

### 👁 Show (Float)

Workflow ID `Bjornulf_ShowFloat` · Menu `Bjornulf`

![👁 Show (Float) · wiring diagram](../docs-cn/art/node-050.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `FLOAT` | `FLOAT` | Connected input |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)
