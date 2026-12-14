# Bjornulf\_custom\_nodes · 接线图册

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

```mermaid
flowchart LR
    N["Loop (Float)"]
    A["from_this · FLOAT<br/>to_that · FLOAT<br/>jump · FLOAT"] -->|必填| N
    N -->|输出| Z["FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `from_this` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `to_that` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `jump` | `FLOAT` | 0.0 ～ 1000.0 |
| 输出 1 | `FLOAT` | `FLOAT` | 列表 |

<a name="node-12"></a>

### ♻ Loop (Integer)

工作流标识 `Bjornulf_LoopInteger`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Loop (Integer)"]
    A["from_this · INT<br/>to_that · INT<br/>jump · INT"] -->|必填| N
    N -->|输出| Z["INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `from_this` | `INT` | 0 ～ 1000 |
| 必填 | `to_that` | `INT` | 0 ～ 1000 |
| 必填 | `jump` | `INT` | 0 ～ 1000 |
| 输出 1 | `INT` | `INT` | 列表 |

<a name="node-13"></a>

### ♻ Loop (Model+Clip+Vae)

工作流标识 `Bjornulf_LoopModelClipVae`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Loop (Model+Clip+Vae)"]
    A["number_of_inputs · INT<br/>model_1 · MODEL<br/>clip_1 · CLIP<br/>vae_1 · VAE<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["MODEL<br/>CLIP<br/>VAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Loop (My combos Sampler Scheduler)"]
    A["combination · COMBO"] -->|必填| N
    N -->|输出| Z["sampler_name · COMBO<br/>scheduler · COMBO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `combination` | `COMBO` | 下拉选项 |
| 输出 1 | `sampler_name` | `COMBO` | 列表 |
| 输出 2 | `scheduler` | `COMBO` | 下拉选项 |

<a name="node-15"></a>

### ♻ Loop (Texts)

工作流标识 `Bjornulf_LoopTexts`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Loop (Texts)"]
    A["number_of_inputs · INT"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_inputs` | `INT` | 2 ～ 50 |
| 输出 1 | `STRING` | `STRING` | 列表 |

<a name="node-16"></a>

### ♻ Loop (✒🗔🅰️ Advanced Write Text)

工作流标识 `Bjornulf_LoopWriteText`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Loop (     Advanced Write Text)"]
    A["text · STRING"] -->|必填| N
    B["variables · STRING"] -->|可选| N
    N -->|输出| Z["texts · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 可选 | `variables` | `STRING` | 接线输入 |
| 输出 1 | `texts` | `STRING` | 列表 |

可作为工作流执行终点。

<a name="node-17"></a>

### ♻ Loop Load checkpoint (Model Selector)

工作流标识 `Bjornulf_LoopModelSelector`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Loop Load checkpoint (Model Selector)"]
    A["number_of_models · INT"] -->|必填| N
    B["model_1 · COMBO<br/>model_2 · COMBO<br/>model_3 · COMBO<br/>model_4 · COMBO<br/>另有 6 项"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>model_path · STRING<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["List Looper (Text Generator Scenes)"]
    A["SELECTION · COMBO<br/>scene_type · COMBO<br/>time_period · COMBO<br/>weather_condition · COMBO<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["List Looper (Text Generator Styles)"]
    A["SELECTION · COMBO<br/>artistic_style · COMBO<br/>color_palette · COMBO<br/>lighting_type · COMBO<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Loop Random Seed"]
    A["num_seeds · INT<br/>generator_seed · INT"] -->|必填| N
    N -->|输出| Z["INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `num_seeds` | `INT` | 1 ～ 1000 |
| 必填 | `generator_seed` | `INT` | 0 ～ 1000000 |
| 输出 1 | `INT` | `INT` | 列表 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
