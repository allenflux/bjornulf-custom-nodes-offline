# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [☁🎨 API Image Generator (Black Forest Labs - Flux) 🎨☁](#node-1) | `Bjornulf_APIGenerateFlux` | 7 / 7 | `IMAGE` |
| [⏸️ Paused. Resume or Stop, Pick 👇](#node-2) | `Bjornulf_PauseResume` | 2 / 0 | `*` |
| [⏸️ Paused. Select input, Pick 👇](#node-3) | `Bjornulf_PickInput` | 2 / 0 | `*` |
| [▢➜⬛ Remove image Transparency (alpha)](#node-4) | `Bjornulf_RemoveTransparency` | 3 / 0 | `IMAGE` |
| [☁🎨 API Image Generator (Stability - Stable Diffusion) 🎨☁](#node-5) | `Bjornulf_APIGenerateStability` | 2 / 5 | `IMAGE` |
| [♻ Loop](#node-6) | `Bjornulf_LoopBasicBatch` | 2 / 1 | `*` |
| [♻ Loop (All Lines from input 🔗 combine by lines)](#node-7) | `Bjornulf_CombineTextsByLines` | 2 / 0 | `STRING` |
| [♻ Loop (All Lines from input)](#node-8) | `Bjornulf_LoopAllLines` | 1 / 0 | `STRING` |
| [♻ Loop (All Samplers)](#node-9) | `Bjornulf_LoopSamplers` | 1 / 0 | `COMBO` |
| [♻ Loop (All Schedulers)](#node-10) | `Bjornulf_LoopSchedulers` | 1 / 0 | `COMBO` |

<a name="node-1"></a>

### ☁🎨 API Image Generator (Black Forest Labs - Flux) 🎨☁

Workflow ID `Bjornulf_APIGenerateFlux` · Menu `BFL API`

![☁🎨 API Image Generator (Black Forest Labs - Flux) 🎨☁ · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `prompt` | `STRING` | Text |
| Required | `model` | `COMBO` | Dropdown |
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `width` | `INT` | 256 to 2752 |
| Required | `height` | `INT` | 256 to 1536 |
| Required | `output_format` | `COMBO` | Dropdown |
| Optional | `seed` | `INT` | Integer |
| Optional | `safety_tolerance` | `INT` | 0 to 6 |
| Optional | `raw` | `BOOLEAN` | Boolean |
| Optional | `image_prompt_strength` | `FLOAT` | 0.0 to 1.0 |
| Optional | `steps` | `INT` | 15 to 50 |
| Optional | `guidance` | `FLOAT` | 1.0 to 100.0 |
| Optional | `prompt_upsampling` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-2"></a>

### ⏸️ Paused. Resume or Stop, Pick 👇

Workflow ID `Bjornulf_PauseResume` · Menu `Bjornulf`

![⏸️ Paused. Resume or Stop, Pick 👇 · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input` | `*` | Connected input |
| Required | `seed` | `INT` | Integer |
| Output 1 | `output` | `*` | Wildcard |

<a name="node-3"></a>

### ⏸️ Paused. Select input, Pick 👇

Workflow ID `Bjornulf_PickInput` · Menu `Bjornulf`

![⏸️ Paused. Select input, Pick 👇 · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_of_inputs` | `INT` | 1 to 10 |
| Required | `seed` | `INT` | Integer |
| Output 1 | `output` | `*` | Wildcard |

<a name="node-4"></a>

### ▢➜⬛ Remove image Transparency (alpha)

Workflow ID `Bjornulf_RemoveTransparency` · Menu `Bjornulf`

![▢➜⬛ Remove image Transparency (alpha) · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `recover_background` | `BOOLEAN` | Boolean |
| Required | `background_color` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-5"></a>

### ☁🎨 API Image Generator (Stability - Stable Diffusion) 🎨☁

Workflow ID `Bjornulf_APIGenerateStability` · Menu `Bjornulf`

![☁🎨 API Image Generator (Stability - Stable Diffusion) 🎨☁ · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `prompt` | `STRING` | Text |
| Optional | `negative_prompt` | `STRING` | Text |
| Optional | `aspect_ratio` | `COMBO` | Dropdown |
| Optional | `seed` | `INT` | Integer |
| Optional | `output_format` | `COMBO` | Dropdown |
| Optional | `strength` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-6"></a>

### ♻ Loop

Workflow ID `Bjornulf_LoopBasicBatch` · Menu `Bjornulf`

![♻ Loop · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `nb_loops` | `INT` | 0 to 1000 |
| Required | `default_text` | `STRING` | Text |
| Optional | `input` | `*` | Wildcard |
| Output 1 | `output` | `*` | List |

<a name="node-7"></a>

### ♻ Loop (All Lines from input 🔗 combine by lines)

Workflow ID `Bjornulf_CombineTextsByLines` · Menu `Bjornulf`

![♻ Loop (All Lines from input 🔗 combine by lines) · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_of_inputs` | `INT` | 1 to 50 |
| Required | `number_of_lines` | `INT` | 1 to 50 |
| Output 1 | `line_1` | `STRING` | List |
| Output 2 | `line_2` | `STRING` | List |
| Output 3 | `line_3` | `STRING` | List |
| Output 4 | `line_4` | `STRING` | List |
| Output 5 | `line_5` | `STRING` | List |
| Output 6 | `line_6` | `STRING` | List |
| Output 7 | `line_7` | `STRING` | List |
| Output 8 | `line_8` | `STRING` | List |
| Output 9 | `line_9` | `STRING` | List |
| Output 10 | `line_10` | `STRING` | List |
| Output 11 | `line_11` | `STRING` | List |
| Output 12 | `line_12` | `STRING` | List |
| Output 13 | `line_13` | `STRING` | List |
| Output 14 | `line_14` | `STRING` | List |
| Output 15 | `line_15` | `STRING` | List |
| Output 16 | `line_16` | `STRING` | List |
| Output 17 | `line_17` | `STRING` | List |
| Output 18 | `line_18` | `STRING` | List |
| Output 19 | `line_19` | `STRING` | List |
| Output 20 | `line_20` | `STRING` | List |
| Output 21 | `line_21` | `STRING` | List |
| Output 22 | `line_22` | `STRING` | List |
| Output 23 | `line_23` | `STRING` | List |
| Output 24 | `line_24` | `STRING` | List |
| Output 25 | `line_25` | `STRING` | List |
| Output 26 | `line_26` | `STRING` | List |
| Output 27 | `line_27` | `STRING` | List |
| Output 28 | `line_28` | `STRING` | List |
| Output 29 | `line_29` | `STRING` | List |
| Output 30 | `line_30` | `STRING` | List |
| Output 31 | `line_31` | `STRING` | List |
| Output 32 | `line_32` | `STRING` | List |
| Output 33 | `line_33` | `STRING` | List |
| Output 34 | `line_34` | `STRING` | List |
| Output 35 | `line_35` | `STRING` | List |
| Output 36 | `line_36` | `STRING` | List |
| Output 37 | `line_37` | `STRING` | List |
| Output 38 | `line_38` | `STRING` | List |
| Output 39 | `line_39` | `STRING` | List |
| Output 40 | `line_40` | `STRING` | List |
| Output 41 | `line_41` | `STRING` | List |
| Output 42 | `line_42` | `STRING` | List |
| Output 43 | `line_43` | `STRING` | List |
| Output 44 | `line_44` | `STRING` | List |
| Output 45 | `line_45` | `STRING` | List |
| Output 46 | `line_46` | `STRING` | List |
| Output 47 | `line_47` | `STRING` | List |
| Output 48 | `line_48` | `STRING` | List |
| Output 49 | `line_49` | `STRING` | List |
| Output 50 | `line_50` | `STRING` | List |

This node can serve as a workflow output.

<a name="node-8"></a>

### ♻ Loop (All Lines from input)

Workflow ID `Bjornulf_LoopAllLines` · Menu `Bjornulf`

![♻ Loop (All Lines from input) · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | List |

<a name="node-9"></a>

### ♻ Loop (All Samplers)

Workflow ID `Bjornulf_LoopSamplers` · Menu `Bjornulf`

![♻ Loop (All Samplers) · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sampler_name` | `COMBO` | Dropdown |
| Output 1 | `sampler_name` | `COMBO` | List |

<a name="node-10"></a>

### ♻ Loop (All Schedulers)

Workflow ID `Bjornulf_LoopSchedulers` · Menu `Bjornulf`

![♻ Loop (All Schedulers) · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `scheduler` | `COMBO` | Dropdown |
| Output 1 | `scheduler` | `COMBO` | List |

[Node index](nodes.md) · [Next](ports-02.md)
