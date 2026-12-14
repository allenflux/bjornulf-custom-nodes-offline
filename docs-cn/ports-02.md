# Bjornulf Custom Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `Bjornulf_LoopFloat`　·　菜单 `Bjornulf`

![♻ Loop (Float) · 接线图](art/node-011.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `from_this` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `to_that` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `jump` | `FLOAT` | 0.0 ～ 1000.0 |
| 输出 1 | `FLOAT` | `FLOAT` | 列表 |

<a name="node-12"></a>

### ♻ Loop (Integer)

工作流标识 `Bjornulf_LoopInteger`　·　菜单 `Bjornulf`

![♻ Loop (Integer) · 接线图](art/node-012.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `from_this` | `INT` | 0 ～ 1000 |
| 必填 | `to_that` | `INT` | 0 ～ 1000 |
| 必填 | `jump` | `INT` | 0 ～ 1000 |
| 输出 1 | `INT` | `INT` | 列表 |

<a name="node-13"></a>

### ♻ Loop (Model+Clip+Vae)

工作流标识 `Bjornulf_LoopModelClipVae`　·　菜单 `Bjornulf`

![♻ Loop (Model+Clip+Vae) · 接线图](art/node-013.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_inputs` | `INT` | 2 ～ 10 |
| 必填 | `model_1` | `MODEL` | 接线输入 |
| 必填 | `clip_1` | `CLIP` | 接线输入 |
| 必填 | `vae_1` | `VAE` | 接线输入 |
| 必填 | `model_2` | `MODEL` | 接线输入 |
| 必填 | `clip_2` | `CLIP` | 接线输入 |
| 必填 | `vae_2` | `VAE` | 接线输入 |
| 输出 1 | `MODEL` | `MODEL` | 列表 |
| 输出 2 | `CLIP` | `CLIP` | 列表 |
| 输出 3 | `VAE` | `VAE` | 列表 |

<a name="node-14"></a>

### ♻ Loop (My combos Sampler⚔Scheduler)

工作流标识 `Bjornulf_LoopCombosSamplersSchedulers`　·　菜单 `Bjornulf`

![♻ Loop (My combos Sampler⚔Scheduler) · 接线图](art/node-014.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `combination` | `COMBO` | 下拉选项 |
| 输出 1 | `sampler_name` | `COMBO` | 列表 |
| 输出 2 | `scheduler` | `COMBO` | 下拉选项 |

<a name="node-15"></a>

### ♻ Loop (Texts)

工作流标识 `Bjornulf_LoopTexts`　·　菜单 `Bjornulf`

![♻ Loop (Texts) · 接线图](art/node-015.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_inputs` | `INT` | 2 ～ 50 |
| 输出 1 | `STRING` | `STRING` | 列表 |

<a name="node-16"></a>

### ♻ Loop (✒🗔🅰️ Advanced Write Text)

工作流标识 `Bjornulf_LoopWriteText`　·　菜单 `Bjornulf`

![♻ Loop (✒🗔🅰️ Advanced Write Text) · 接线图](art/node-016.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 可选 | `variables` | `STRING` | 接线输入 |
| 输出 1 | `texts` | `STRING` | 列表 |

可作为工作流执行终点。

<a name="node-17"></a>

### ♻ Loop Load checkpoint (Model Selector)

工作流标识 `Bjornulf_LoopModelSelector`　·　菜单 `Bjornulf`

![♻ Loop Load checkpoint (Model Selector) · 接线图](art/node-017.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_models` | `INT` | 1 ～ 20 |
| 可选 | `model_1` | `COMBO` | 下拉选项 |
| 可选 | `model_2` | `COMBO` | 下拉选项 |
| 可选 | `model_3` | `COMBO` | 下拉选项 |
| 可选 | `model_4` | `COMBO` | 下拉选项 |
| 可选 | `model_5` | `COMBO` | 下拉选项 |
| 可选 | `model_6` | `COMBO` | 下拉选项 |
| 可选 | `model_7` | `COMBO` | 下拉选项 |
| 可选 | `model_8` | `COMBO` | 下拉选项 |
| 可选 | `model_9` | `COMBO` | 下拉选项 |
| 可选 | `model_10` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 列表 |
| 输出 2 | `clip` | `CLIP` | 列表 |
| 输出 3 | `vae` | `VAE` | 列表 |
| 输出 4 | `model_path` | `STRING` | 列表 |
| 输出 5 | `model_name` | `STRING` | 列表 |
| 输出 6 | `model_folder` | `STRING` | 列表 |

<a name="node-18"></a>

### ♻🌄📝 List Looper (Text Generator Scenes)

工作流标识 `Bjornulf_ListLooperScene`　·　菜单 `Bjornulf`

![♻🌄📝 List Looper (Text Generator Scenes) · 接线图](art/node-018.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `SELECTION` | `COMBO` | 下拉选项 |
| 必填 | `scene_type` | `COMBO` | 下拉选项 |
| 必填 | `time_period` | `COMBO` | 下拉选项 |
| 必填 | `weather_condition` | `COMBO` | 下拉选项 |
| 必填 | `ambiance` | `COMBO` | 下拉选项 |
| 必填 | `setting` | `COMBO` | 下拉选项 |
| 输出 1 | `*` | `*` | 列表 |

<a name="node-19"></a>

### ♻🎨📝 List Looper (Text Generator Styles)

工作流标识 `Bjornulf_ListLooperStyle`　·　菜单 `Bjornulf`

![♻🎨📝 List Looper (Text Generator Styles) · 接线图](art/node-019.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `SELECTION` | `COMBO` | 下拉选项 |
| 必填 | `artistic_style` | `COMBO` | 下拉选项 |
| 必填 | `color_palette` | `COMBO` | 下拉选项 |
| 必填 | `lighting_type` | `COMBO` | 下拉选项 |
| 必填 | `mood` | `COMBO` | 下拉选项 |
| 必填 | `composition` | `COMBO` | 下拉选项 |
| 输出 1 | `*` | `*` | 列表 |

<a name="node-20"></a>

### ♻🎲 Loop Random Seed

工作流标识 `Bjornulf_LoopRandomSeed`　·　菜单 `Bjornulf`

![♻🎲 Loop Random Seed · 接线图](art/node-020.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `num_seeds` | `INT` | 1 ～ 1000 |
| 必填 | `generator_seed` | `INT` | 0 ～ 1000000 |
| 输出 1 | `INT` | `INT` | 列表 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
