# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [✒👉 Write Pick Me Chain](#node-31) | `Bjornulf_WriteTextPickMeChain` | 2 / 1 | `STRING` |
| [✒🗔🅰️ Advanced Write Text](#node-32) | `Bjornulf_WriteTextAdvanced` | 1 / 2 | `STRING` |
| [✨➜📝 Anything to Text](#node-33) | `Bjornulf_AnythingToText` | 1 / 0 | `STRING` |
| [✨➜🔢 Anything to Float](#node-34) | `Bjornulf_AnythingToFloat` | 1 / 0 | `FLOAT` |
| [✨➜🔢 Anything to Int](#node-35) | `Bjornulf_AnythingToInt` | 1 / 0 | `INT` |
| [🌄📝 Text Generator (Scene)](#node-36) | `Bjornulf_TextGeneratorScene` | 6 / 0 | `GEN_SCENE,STRING` |
| [🌎✒👉 Global Write Pick Me](#node-37) | `Bjornulf_WriteTextPickMeGlobal` | 3 / 0 | `STRING` |
| [🌎🎲 Global Seed Manager](#node-38) | `Bjornulf_GlobalSeedManager` | 1 / 0 | `INT` · `STRING` |
| [🌎📥 Load Global Pick Me](#node-39) | `Bjornulf_LoadTextPickMeGlobal` | 1 / 0 | `STRING` |
| [🎨📜 Style Selector (🎲 or ♻ or ♻📑) + Civitai urn](#node-40) | `Bjornulf_StyleSelector` | 8 / 0 | `STRING` |

<a name="node-31"></a>

### ✒👉 Write Pick Me Chain

Workflow ID `Bjornulf_WriteTextPickMeChain` · Menu `Bjornulf`

![✒👉 Write Pick Me Chain · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `picked` | `BOOLEAN` | Boolean |
| Required | `text` | `STRING` | Text |
| Optional | `pickme_chain` | `STRING` | Connected input |
| Output 1 | `text` | `STRING` | Text |
| Output 2 | `chain_text` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-32"></a>

### ✒🗔🅰️ Advanced Write Text

Workflow ID `Bjornulf_WriteTextAdvanced` · Menu `Bjornulf`

![✒🗔🅰️ Advanced Write Text · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Optional | `variables` | `STRING` | Connected input |
| Optional | `seed` | `INT` | Integer |
| Output 1 | `text` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-33"></a>

### ✨➜📝 Anything to Text

Workflow ID `Bjornulf_AnythingToText` · Menu `Bjornulf`

![✨➜📝 Anything to Text · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anything` | `*` | Connected input |
| Output 1 | `text` | `STRING` | Text |

<a name="node-34"></a>

### ✨➜🔢 Anything to Float

Workflow ID `Bjornulf_AnythingToFloat` · Menu `Bjornulf`

![✨➜🔢 Anything to Float · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anything` | `*` | Connected input |
| Output 1 | `float` | `FLOAT` | Float |

<a name="node-35"></a>

### ✨➜🔢 Anything to Int

Workflow ID `Bjornulf_AnythingToInt` · Menu `Bjornulf`

![✨➜🔢 Anything to Int · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anything` | `*` | Connected input |
| Output 1 | `integer` | `INT` | Integer |

<a name="node-36"></a>

### 🌄📝 Text Generator (Scene)

Workflow ID `Bjornulf_TextGeneratorScene` · Menu `Bjornulf`

![🌄📝 Text Generator (Scene) · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Required | `scene_type` | `COMBO` | Dropdown |
| Required | `time_period` | `COMBO` | Dropdown |
| Required | `weather_condition` | `COMBO` | Dropdown |
| Required | `setting` | `COMBO` | Dropdown |
| Required | `CUSTOM_PROMPT` | `STRING` | Text |
| Output 1 | `GEN_SCENE` | `GEN_SCENE,STRING` | — |

<a name="node-37"></a>

### 🌎✒👉 Global Write Pick Me

Workflow ID `Bjornulf_WriteTextPickMeGlobal` · Menu `Bjornulf`

![🌎✒👉 Global Write Pick Me · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `global_pickme_id` | `STRING` | Text |
| Required | `picked` | `BOOLEAN` | Boolean |
| Required | `text` | `STRING` | Text |
| Output 1 | `text` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-38"></a>

### 🌎🎲 Global Seed Manager

Workflow ID `Bjornulf_GlobalSeedManager` · Menu `Bjornulf`

![🌎🎲 Global Seed Manager · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Output 1 | `new_seed_INT` | `INT` | Integer |
| Output 2 | `new_seed_STRING` | `STRING` | Text |
| Output 3 | `previous_seed_INT` | `INT` | Integer |
| Output 4 | `all_seeds_LIST` | `STRING` | Text |

<a name="node-39"></a>

### 🌎📥 Load Global Pick Me

Workflow ID `Bjornulf_LoadTextPickMeGlobal` · Menu `Bjornulf`

![🌎📥 Load Global Pick Me · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `global_pickme_id` | `STRING` | Text |
| Output 1 | `picked_text` | `STRING` | Text |
| Output 2 | `picked_text_as_variable` | `STRING` | Text |
| Output 3 | `random` | `STRING` | Text |

<a name="node-40"></a>

### 🎨📜 Style Selector (🎲 or ♻ or ♻📑) + Civitai urn

Workflow ID `Bjornulf_StyleSelector` · Menu `Bjornulf`

![🎨📜 Style Selector (🎲 or ♻ or ♻📑) + Civitai urn · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `category` | `COMBO` | Dropdown |
| Required | `style` | `COMBO` | Dropdown |
| Required | `model` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `LOOP_random_LIST` | `BOOLEAN` | Boolean |
| Required | `LOOP_style_LIST` | `BOOLEAN` | Boolean |
| Required | `LOOP_SEQUENTIAL` | `BOOLEAN` | Boolean |
| Required | `jump` | `INT` | 1 to 100 |
| Output 1 | `selected_category` | `STRING` | Text |
| Output 2 | `selected_style_LIST` | `STRING` | List |
| Output 3 | `recommended_with_selected_category` | `STRING` | Text |
| Output 4 | `random_LIST_with_selected_category` | `STRING` | List |

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
