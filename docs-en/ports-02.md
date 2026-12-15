# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [♻ Loop (Float)](#node-11) | `Bjornulf_LoopFloat` | 3 / 0 | `FLOAT` |
| [♻ Loop (Integer)](#node-12) | `Bjornulf_LoopInteger` | 3 / 0 | `INT` |
| [♻ Loop (Model+Clip+Vae)](#node-13) | `Bjornulf_LoopModelClipVae` | 7 / 0 | `MODEL` · `CLIP` · `VAE` |
| [♻ Loop (My combos Sampler⚔Scheduler)](#node-14) | `Bjornulf_LoopCombosSamplersSchedulers` | 1 / 0 | `COMBO` |
| [♻ Loop (Texts)](#node-15) | `Bjornulf_LoopTexts` | 1 / 0 | `STRING` |
| [♻ Loop (✒🗔🅰️ Advanced Write Text)](#node-16) | `Bjornulf_LoopWriteText` | 1 / 1 | `STRING` |
| [♻ Loop Load checkpoint (Model Selector)](#node-17) | `Bjornulf_LoopModelSelector` | 1 / 10 | `MODEL` · `CLIP` · `VAE` … |
| [♻🌄📝 List Looper (Text Generator Scenes)](#node-18) | `Bjornulf_ListLooperScene` | 6 / 0 | `*` |
| [♻🎨📝 List Looper (Text Generator Styles)](#node-19) | `Bjornulf_ListLooperStyle` | 6 / 0 | `*` |
| [♻🎲 Loop Random Seed](#node-20) | `Bjornulf_LoopRandomSeed` | 2 / 0 | `INT` |

<a name="node-11"></a>

### ♻ Loop (Float)

Workflow ID `Bjornulf_LoopFloat` · Menu `Bjornulf`

![♻ Loop (Float) · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `from_this` | `FLOAT` | 0.0 to 1000.0 |
| Required | `to_that` | `FLOAT` | 0.0 to 1000.0 |
| Required | `jump` | `FLOAT` | 0.0 to 1000.0 |
| Output 1 | `FLOAT` | `FLOAT` | List |

<a name="node-12"></a>

### ♻ Loop (Integer)

Workflow ID `Bjornulf_LoopInteger` · Menu `Bjornulf`

![♻ Loop (Integer) · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `from_this` | `INT` | 0 to 1000 |
| Required | `to_that` | `INT` | 0 to 1000 |
| Required | `jump` | `INT` | 0 to 1000 |
| Output 1 | `INT` | `INT` | List |

<a name="node-13"></a>

### ♻ Loop (Model+Clip+Vae)

Workflow ID `Bjornulf_LoopModelClipVae` · Menu `Bjornulf`

![♻ Loop (Model+Clip+Vae) · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_of_inputs` | `INT` | 2 to 10 |
| Required | `model_1` | `MODEL` | Connected input |
| Required | `clip_1` | `CLIP` | Connected input |
| Required | `vae_1` | `VAE` | Connected input |
| Required | `model_2` | `MODEL` | Connected input |
| Required | `clip_2` | `CLIP` | Connected input |
| Required | `vae_2` | `VAE` | Connected input |
| Output 1 | `MODEL` | `MODEL` | List |
| Output 2 | `CLIP` | `CLIP` | List |
| Output 3 | `VAE` | `VAE` | List |

<a name="node-14"></a>

### ♻ Loop (My combos Sampler⚔Scheduler)

Workflow ID `Bjornulf_LoopCombosSamplersSchedulers` · Menu `Bjornulf`

![♻ Loop (My combos Sampler⚔Scheduler) · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `combination` | `COMBO` | Dropdown |
| Output 1 | `sampler_name` | `COMBO` | List |
| Output 2 | `scheduler` | `COMBO` | Dropdown |

<a name="node-15"></a>

### ♻ Loop (Texts)

Workflow ID `Bjornulf_LoopTexts` · Menu `Bjornulf`

![♻ Loop (Texts) · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_of_inputs` | `INT` | 2 to 50 |
| Output 1 | `STRING` | `STRING` | List |

<a name="node-16"></a>

### ♻ Loop (✒🗔🅰️ Advanced Write Text)

Workflow ID `Bjornulf_LoopWriteText` · Menu `Bjornulf`

![♻ Loop (✒🗔🅰️ Advanced Write Text) · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Optional | `variables` | `STRING` | Connected input |
| Output 1 | `texts` | `STRING` | List |

This node can serve as a workflow output.

<a name="node-17"></a>

### ♻ Loop Load checkpoint (Model Selector)

Workflow ID `Bjornulf_LoopModelSelector` · Menu `Bjornulf`

![♻ Loop Load checkpoint (Model Selector) · wiring diagram](../docs-cn/art/node-017.svg)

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
| Output 1 | `model` | `MODEL` | List |
| Output 2 | `clip` | `CLIP` | List |
| Output 3 | `vae` | `VAE` | List |
| Output 4 | `model_path` | `STRING` | List |
| Output 5 | `model_name` | `STRING` | List |
| Output 6 | `model_folder` | `STRING` | List |

<a name="node-18"></a>

### ♻🌄📝 List Looper (Text Generator Scenes)

Workflow ID `Bjornulf_ListLooperScene` · Menu `Bjornulf`

![♻🌄📝 List Looper (Text Generator Scenes) · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `SELECTION` | `COMBO` | Dropdown |
| Required | `scene_type` | `COMBO` | Dropdown |
| Required | `time_period` | `COMBO` | Dropdown |
| Required | `weather_condition` | `COMBO` | Dropdown |
| Required | `ambiance` | `COMBO` | Dropdown |
| Required | `setting` | `COMBO` | Dropdown |
| Output 1 | `*` | `*` | List |

<a name="node-19"></a>

### ♻🎨📝 List Looper (Text Generator Styles)

Workflow ID `Bjornulf_ListLooperStyle` · Menu `Bjornulf`

![♻🎨📝 List Looper (Text Generator Styles) · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `SELECTION` | `COMBO` | Dropdown |
| Required | `artistic_style` | `COMBO` | Dropdown |
| Required | `color_palette` | `COMBO` | Dropdown |
| Required | `lighting_type` | `COMBO` | Dropdown |
| Required | `mood` | `COMBO` | Dropdown |
| Required | `composition` | `COMBO` | Dropdown |
| Output 1 | `*` | `*` | List |

<a name="node-20"></a>

### ♻🎲 Loop Random Seed

Workflow ID `Bjornulf_LoopRandomSeed` · Menu `Bjornulf`

![♻🎲 Loop Random Seed · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `num_seeds` | `INT` | 1 to 1000 |
| Required | `generator_seed` | `INT` | 0 to 1000000 |
| Output 1 | `INT` | `INT` | List |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
