# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [👁 Show (Int)](#node-51) | `Bjornulf_ShowInt` | 1 / 0 | Output node |
| [👁 Show (JSON)](#node-52) | `Bjornulf_ShowJson` | 1 / 0 | Output node |
| [👁 Show (String/Text)](#node-53) | `Bjornulf_ShowStringText` | 1 / 0 | Output node |
| [👁 Show (Text, Int, Float)](#node-54) | `Bjornulf_ShowText` | 1 / 0 | Output node |
| [👑 Combine Loras, Lora stack](#node-55) | `Bjornulf_AllLoraSelector` | 3 / 60 | `MODEL` · `CLIP` · `STRING` |
| [👗 Text Generator (Outfit Female)](#node-56) | `Bjornulf_TextGeneratorOutfitFemale` | 28 / 0 | `GEN_OUTFIT,STRING` |
| [👚 Text Generator (Outfit Male)](#node-57) | `Bjornulf_TextGeneratorOutfitMale` | 24 / 0 | `GEN_OUTFIT,STRING` |
| [👨‍🦰📝 Text Generator (Character Male)](#node-58) | `Bjornulf_TextGeneratorCharacterMale` | 16 / 3 | `GEN_CHARACTER,STRING` |
| [👩‍🦰📝 Text Generator (Character Female)](#node-59) | `Bjornulf_TextGeneratorCharacterFemale` | 17 / 3 | `GEN_CHARACTER,STRING` |
| [👺➜▢ Convert mask to rectangle](#node-60) | `Bjornulf_BoundingRectangleMask` | 5 / 0 | `MASK` |

<a name="node-51"></a>

### 👁 Show (Int)

Workflow ID `Bjornulf_ShowInt` · Menu `Bjornulf`

![👁 Show (Int) · wiring diagram](../docs-cn/art/node-051.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `INT` | `INT` | Connected input |

This node can serve as a workflow output.

<a name="node-52"></a>

### 👁 Show (JSON)

Workflow ID `Bjornulf_ShowJson` · Menu `Bjornulf`

![👁 Show (JSON) · wiring diagram](../docs-cn/art/node-052.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `STRING` | `STRING` | Connected input |

This node can serve as a workflow output.

<a name="node-53"></a>

### 👁 Show (String/Text)

Workflow ID `Bjornulf_ShowStringText` · Menu `Bjornulf`

![👁 Show (String/Text) · wiring diagram](../docs-cn/art/node-053.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `STRING` | `STRING` | Connected input |

This node can serve as a workflow output.

<a name="node-54"></a>

### 👁 Show (Text, Int, Float)

Workflow ID `Bjornulf_ShowText` · Menu `Bjornulf`

![👁 Show (Text, Int, Float) · wiring diagram](../docs-cn/art/node-054.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text_int_float` | `*` | Connected input |

This node can serve as a workflow output.

<a name="node-55"></a>

### 👑 Combine Loras, Lora stack

Workflow ID `Bjornulf_AllLoraSelector` · Menu `Bjornulf`

![👑 Combine Loras, Lora stack · wiring diagram](../docs-cn/art/node-055.svg)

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
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `lora_paths` | `STRING` | Text |
| Output 4 | `lora_names` | `STRING` | Text |
| Output 5 | `lora_folders` | `STRING` | Text |

<a name="node-56"></a>

### 👗 Text Generator (Outfit Female)

Workflow ID `Bjornulf_TextGeneratorOutfitFemale` · Menu `Bjornulf`

![👗 Text Generator (Outfit Female) · wiring diagram](../docs-cn/art/node-056.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Required | `top` | `COMBO` | Dropdown |
| Required | `COLOR_top` | `COMBO` | Dropdown |
| Required | `bottom` | `COMBO` | Dropdown |
| Required | `COLOR_bottom` | `COMBO` | Dropdown |
| Required | `dress` | `COMBO` | Dropdown |
| Required | `COLOR_dress` | `COMBO` | Dropdown |
| Required | `full_body` | `COMBO` | Dropdown |
| Required | `COLOR_full_body` | `COMBO` | Dropdown |
| Required | `footwear` | `COMBO` | Dropdown |
| Required | `COLOR_footwear` | `COMBO` | Dropdown |
| Required | `head_item` | `COMBO` | Dropdown |
| Required | `COLOR_head_item` | `COMBO` | Dropdown |
| Required | `eye_item` | `COMBO` | Dropdown |
| Required | `COLOR_eye_item` | `COMBO` | Dropdown |
| Required | `mouth_item` | `COMBO` | Dropdown |
| Required | `COLOR_mouth_item` | `COMBO` | Dropdown |
| Required | `accessories` | `COMBO` | Dropdown |
| Required | `COLOR_accessories` | `COMBO` | Dropdown |
| Required | `armors` | `COMBO` | Dropdown |
| Required | `uniforms` | `COMBO` | Dropdown |
| Required | `material` | `COMBO` | Dropdown |
| Required | `pattern` | `COMBO` | Dropdown |
| Required | `style_details` | `COMBO` | Dropdown |
| Required | `style` | `COMBO` | Dropdown |
| Required | `cosplay` | `COMBO` | Dropdown |
| Required | `cosplay_description` | `BOOLEAN` | Boolean |
| Required | `CUSTOM_PROMPT` | `STRING` | Text |
| Output 1 | `GEN_OUTFIT` | `GEN_OUTFIT,STRING` | — |

<a name="node-57"></a>

### 👚 Text Generator (Outfit Male)

Workflow ID `Bjornulf_TextGeneratorOutfitMale` · Menu `Bjornulf`

![👚 Text Generator (Outfit Male) · wiring diagram](../docs-cn/art/node-057.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Required | `top` | `COMBO` | Dropdown |
| Required | `COLOR_top` | `COMBO` | Dropdown |
| Required | `bottom` | `COMBO` | Dropdown |
| Required | `COLOR_bottom` | `COMBO` | Dropdown |
| Required | `footwear` | `COMBO` | Dropdown |
| Required | `COLOR_footwear` | `COMBO` | Dropdown |
| Required | `head_item` | `COMBO` | Dropdown |
| Required | `COLOR_head_item` | `COMBO` | Dropdown |
| Required | `eye_item` | `COMBO` | Dropdown |
| Required | `COLOR_eye_item` | `COMBO` | Dropdown |
| Required | `mouth_item` | `COMBO` | Dropdown |
| Required | `COLOR_mouth_item` | `COMBO` | Dropdown |
| Required | `accessories` | `COMBO` | Dropdown |
| Required | `COLOR_accessories` | `COMBO` | Dropdown |
| Required | `armors` | `COMBO` | Dropdown |
| Required | `uniforms` | `COMBO` | Dropdown |
| Required | `material` | `COMBO` | Dropdown |
| Required | `pattern` | `COMBO` | Dropdown |
| Required | `style_details` | `COMBO` | Dropdown |
| Required | `style` | `COMBO` | Dropdown |
| Required | `cosplay` | `COMBO` | Dropdown |
| Required | `cosplay_description` | `BOOLEAN` | Boolean |
| Required | `CUSTOM_PROMPT` | `STRING` | Text |
| Output 1 | `GEN_OUTFIT` | `GEN_OUTFIT,STRING` | — |

<a name="node-58"></a>

### 👨‍🦰📝 Text Generator (Character Male)

Workflow ID `Bjornulf_TextGeneratorCharacterMale` · Menu `Bjornulf`

![👨‍🦰📝 Text Generator (Character Male) · wiring diagram](../docs-cn/art/node-058.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `number_of_characters` | `INT` | 1 to 10 |
| Required | `seed` | `INT` | Integer |
| Required | `location_on_image` | `COMBO` | Dropdown |
| Required | `ethnicity` | `COMBO` | Dropdown |
| Required | `ethnicity_description` | `BOOLEAN` | Boolean |
| Required | `nationality` | `COMBO` | Dropdown |
| Required | `age` | `COMBO` | Dropdown |
| Required | `add_specific_age` | `STRING` | Text |
| Required | `body_shape` | `COMBO` | Dropdown |
| Required | `skin_tone` | `COMBO` | Dropdown |
| Required | `facial_hair` | `COMBO` | Dropdown |
| Required | `eye_color` | `COMBO` | Dropdown |
| Required | `hair_style` | `COMBO` | Dropdown |
| Required | `hair_color` | `COMBO` | Dropdown |
| Required | `CUSTOM_PROMPT` | `STRING` | Text |
| Optional | `add_GEN_CHARACTER` | `GEN_CHARACTER,STRING` | — |
| Optional | `GEN_OUTFIT` | `GEN_OUTFIT,STRING` | — |
| Optional | `GEN_POSE` | `GEN_POSE,STRING` | — |
| Output 1 | `GEN_CHARACTER` | `GEN_CHARACTER,STRING` | — |

<a name="node-59"></a>

### 👩‍🦰📝 Text Generator (Character Female)

Workflow ID `Bjornulf_TextGeneratorCharacterFemale` · Menu `Bjornulf`

![👩‍🦰📝 Text Generator (Character Female) · wiring diagram](../docs-cn/art/node-059.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `number_of_characters` | `INT` | 1 to 10 |
| Required | `seed` | `INT` | Integer |
| Required | `location_on_image` | `COMBO` | Dropdown |
| Required | `ethnicity` | `COMBO` | Dropdown |
| Required | `ethnicity_description` | `BOOLEAN` | Boolean |
| Required | `nationality` | `COMBO` | Dropdown |
| Required | `age` | `COMBO` | Dropdown |
| Required | `add_specific_age` | `STRING` | Text |
| Required | `body_shape` | `COMBO` | Dropdown |
| Required | `breasts` | `COMBO` | Dropdown |
| Required | `ass` | `COMBO` | Dropdown |
| Required | `skin_tone` | `COMBO` | Dropdown |
| Required | `eye_color` | `COMBO` | Dropdown |
| Required | `hair_style` | `COMBO` | Dropdown |
| Required | `hair_color` | `COMBO` | Dropdown |
| Required | `CUSTOM_PROMPT` | `STRING` | Text |
| Optional | `add_GEN_CHARACTER` | `GEN_CHARACTER,STRING` | — |
| Optional | `GEN_OUTFIT` | `GEN_OUTFIT,STRING` | — |
| Optional | `GEN_POSE` | `GEN_POSE,STRING` | — |
| Output 1 | `GEN_CHARACTER` | `GEN_CHARACTER,STRING` | — |

<a name="node-60"></a>

### 👺➜▢ Convert mask to rectangle

Workflow ID `Bjornulf_BoundingRectangleMask` · Menu `Bjornulf`

![👺➜▢ Convert mask to rectangle · wiring diagram](../docs-cn/art/node-060.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `up` | `INT` | -10000 to 10000 |
| Required | `down` | `INT` | -10000 to 10000 |
| Required | `right` | `INT` | -10000 to 10000 |
| Required | `left` | `INT` | -10000 to 10000 |
| Output 1 | `MASK` | `MASK` | Mask |

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)
