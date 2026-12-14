# Bjornulf Custom Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `Bjornulf_WriteTextPickMeChain`　·　菜单 `Bjornulf`

![✒👉 Write Pick Me Chain · 接线图](art/node-031.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `picked` | `BOOLEAN` | 布尔值 |
| 必填 | `text` | `STRING` | 文本 |
| 可选 | `pickme_chain` | `STRING` | 接线输入 |
| 输出 1 | `text` | `STRING` | 文本 |
| 输出 2 | `chain_text` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-32"></a>

### ✒🗔🅰️ Advanced Write Text

工作流标识 `Bjornulf_WriteTextAdvanced`　·　菜单 `Bjornulf`

![✒🗔🅰️ Advanced Write Text · 接线图](art/node-032.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 可选 | `variables` | `STRING` | 接线输入 |
| 可选 | `seed` | `INT` | 整数 |
| 输出 1 | `text` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-33"></a>

### ✨➜📝 Anything to Text

工作流标识 `Bjornulf_AnythingToText`　·　菜单 `Bjornulf`

![✨➜📝 Anything to Text · 接线图](art/node-033.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anything` | `*` | 接线输入 |
| 输出 1 | `text` | `STRING` | 文本 |

<a name="node-34"></a>

### ✨➜🔢 Anything to Float

工作流标识 `Bjornulf_AnythingToFloat`　·　菜单 `Bjornulf`

![✨➜🔢 Anything to Float · 接线图](art/node-034.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anything` | `*` | 接线输入 |
| 输出 1 | `float` | `FLOAT` | 浮点数 |

<a name="node-35"></a>

### ✨➜🔢 Anything to Int

工作流标识 `Bjornulf_AnythingToInt`　·　菜单 `Bjornulf`

![✨➜🔢 Anything to Int · 接线图](art/node-035.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anything` | `*` | 接线输入 |
| 输出 1 | `integer` | `INT` | 整数 |

<a name="node-36"></a>

### 🌄📝 Text Generator (Scene)

工作流标识 `Bjornulf_TextGeneratorScene`　·　菜单 `Bjornulf`

![🌄📝 Text Generator (Scene) · 接线图](art/node-036.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `scene_type` | `COMBO` | 下拉选项 |
| 必填 | `time_period` | `COMBO` | 下拉选项 |
| 必填 | `weather_condition` | `COMBO` | 下拉选项 |
| 必填 | `setting` | `COMBO` | 下拉选项 |
| 必填 | `CUSTOM_PROMPT` | `STRING` | 文本 |
| 输出 1 | `GEN_SCENE` | `GEN_SCENE,STRING` | — |

<a name="node-37"></a>

### 🌎✒👉 Global Write Pick Me

工作流标识 `Bjornulf_WriteTextPickMeGlobal`　·　菜单 `Bjornulf`

![🌎✒👉 Global Write Pick Me · 接线图](art/node-037.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `global_pickme_id` | `STRING` | 文本 |
| 必填 | `picked` | `BOOLEAN` | 布尔值 |
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `text` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-38"></a>

### 🌎🎲 Global Seed Manager

工作流标识 `Bjornulf_GlobalSeedManager`　·　菜单 `Bjornulf`

![🌎🎲 Global Seed Manager · 接线图](art/node-038.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `new_seed_INT` | `INT` | 整数 |
| 输出 2 | `new_seed_STRING` | `STRING` | 文本 |
| 输出 3 | `previous_seed_INT` | `INT` | 整数 |
| 输出 4 | `all_seeds_LIST` | `STRING` | 文本 |

<a name="node-39"></a>

### 🌎📥 Load Global Pick Me

工作流标识 `Bjornulf_LoadTextPickMeGlobal`　·　菜单 `Bjornulf`

![🌎📥 Load Global Pick Me · 接线图](art/node-039.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `global_pickme_id` | `STRING` | 文本 |
| 输出 1 | `picked_text` | `STRING` | 文本 |
| 输出 2 | `picked_text_as_variable` | `STRING` | 文本 |
| 输出 3 | `random` | `STRING` | 文本 |

<a name="node-40"></a>

### 🎨📜 Style Selector (🎲 or ♻ or ♻📑) + Civitai urn

工作流标识 `Bjornulf_StyleSelector`　·　菜单 `Bjornulf`

![🎨📜 Style Selector (🎲 or ♻ or ♻📑) + Civitai urn · 接线图](art/node-040.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `category` | `COMBO` | 下拉选项 |
| 必填 | `style` | `COMBO` | 下拉选项 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `LOOP_random_LIST` | `BOOLEAN` | 布尔值 |
| 必填 | `LOOP_style_LIST` | `BOOLEAN` | 布尔值 |
| 必填 | `LOOP_SEQUENTIAL` | `BOOLEAN` | 布尔值 |
| 必填 | `jump` | `INT` | 1 ～ 100 |
| 输出 1 | `selected_category` | `STRING` | 文本 |
| 输出 2 | `selected_style_LIST` | `STRING` | 列表 |
| 输出 3 | `recommended_with_selected_category` | `STRING` | 文本 |
| 输出 4 | `random_LIST_with_selected_category` | `STRING` | 列表 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
