# Bjornulf\_custom\_nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `Bjornulf_APIGenerateFlux`　·　菜单 `BFL API`

```mermaid
flowchart LR
    N["API Image Generator (Black Forest Labs - Flux)"]
    A["api_key · STRING<br/>prompt · STRING<br/>model · COMBO<br/>aspect_ratio · COMBO<br/>另有 3 项"] -->|必填| N
    B["seed · INT<br/>safety_tolerance · INT<br/>raw · BOOLEAN<br/>image_prompt_strength · FLOAT<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `width` | `INT` | 256 ～ 2752 |
| 必填 | `height` | `INT` | 256 ～ 1536 |
| 必填 | `output_format` | `COMBO` | 下拉选项 |
| 可选 | `seed` | `INT` | 整数 |
| 可选 | `safety_tolerance` | `INT` | 0 ～ 6 |
| 可选 | `raw` | `BOOLEAN` | 布尔值 |
| 可选 | `image_prompt_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `steps` | `INT` | 15 ～ 50 |
| 可选 | `guidance` | `FLOAT` | 1.0 ～ 100.0 |
| 可选 | `prompt_upsampling` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-2"></a>

### ⏸️ Paused. Resume or Stop, Pick 👇

工作流标识 `Bjornulf_PauseResume`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Paused. Resume or Stop  Pick"]
    A["input · *<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["output · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input` | `*` | 接线输入 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `output` | `*` | 通配类型 |

<a name="node-3"></a>

### ⏸️ Paused. Select input, Pick 👇

工作流标识 `Bjornulf_PickInput`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Paused. Select input  Pick"]
    A["number_of_inputs · INT<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["output · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_inputs` | `INT` | 1 ～ 10 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `output` | `*` | 通配类型 |

<a name="node-4"></a>

### ▢➜⬛ Remove image Transparency (alpha)

工作流标识 `Bjornulf_RemoveTransparency`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Remove image Transparency (alpha)"]
    A["image · IMAGE<br/>recover_background · BOOLEAN<br/>background_color · COMBO"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `recover_background` | `BOOLEAN` | 布尔值 |
| 必填 | `background_color` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-5"></a>

### ☁🎨 API Image Generator (Stability - Stable Diffusion) 🎨☁

工作流标识 `Bjornulf_APIGenerateStability`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["API Image Generator (Stability - Stable Diffusion)"]
    A["api_key · STRING<br/>prompt · STRING"] -->|必填| N
    B["negative_prompt · STRING<br/>aspect_ratio · COMBO<br/>seed · INT<br/>output_format · COMBO<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `prompt` | `STRING` | 文本 |
| 可选 | `negative_prompt` | `STRING` | 文本 |
| 可选 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 可选 | `seed` | `INT` | 整数 |
| 可选 | `output_format` | `COMBO` | 下拉选项 |
| 可选 | `strength` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-6"></a>

### ♻ Loop

工作流标识 `Bjornulf_LoopBasicBatch`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Loop"]
    A["nb_loops · INT<br/>default_text · STRING"] -->|必填| N
    B["input · *"] -->|可选| N
    N -->|输出| Z["output · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `nb_loops` | `INT` | 0 ～ 1000 |
| 必填 | `default_text` | `STRING` | 文本 |
| 可选 | `input` | `*` | 通配类型 |
| 输出 1 | `output` | `*` | 列表 |

<a name="node-7"></a>

### ♻ Loop (All Lines from input 🔗 combine by lines)

工作流标识 `Bjornulf_CombineTextsByLines`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Loop (All Lines from input   combine by lines)"]
    A["number_of_inputs · INT<br/>number_of_lines · INT"] -->|必填| N
    N -->|输出| Z["line_1 · STRING<br/>line_2 · STRING<br/>line_3 · STRING<br/>line_4 · STRING<br/>另有 46 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_inputs` | `INT` | 1 ～ 50 |
| 必填 | `number_of_lines` | `INT` | 1 ～ 50 |
| 输出 1 | `line_1` | `STRING` | 列表 |
| 输出 2 | `line_2` | `STRING` | 列表 |
| 输出 3 | `line_3` | `STRING` | 列表 |
| 输出 4 | `line_4` | `STRING` | 列表 |
| 输出 5 | `line_5` | `STRING` | 列表 |
| 输出 6 | `line_6` | `STRING` | 列表 |
| 输出 7 | `line_7` | `STRING` | 列表 |
| 输出 8 | `line_8` | `STRING` | 列表 |
| 输出 9 | `line_9` | `STRING` | 列表 |
| 输出 10 | `line_10` | `STRING` | 列表 |
| 输出 11 | `line_11` | `STRING` | 列表 |
| 输出 12 | `line_12` | `STRING` | 列表 |
| 输出 13 | `line_13` | `STRING` | 列表 |
| 输出 14 | `line_14` | `STRING` | 列表 |
| 输出 15 | `line_15` | `STRING` | 列表 |
| 输出 16 | `line_16` | `STRING` | 列表 |
| 输出 17 | `line_17` | `STRING` | 列表 |
| 输出 18 | `line_18` | `STRING` | 列表 |
| 输出 19 | `line_19` | `STRING` | 列表 |
| 输出 20 | `line_20` | `STRING` | 列表 |
| 输出 21 | `line_21` | `STRING` | 列表 |
| 输出 22 | `line_22` | `STRING` | 列表 |
| 输出 23 | `line_23` | `STRING` | 列表 |
| 输出 24 | `line_24` | `STRING` | 列表 |
| 输出 25 | `line_25` | `STRING` | 列表 |
| 输出 26 | `line_26` | `STRING` | 列表 |
| 输出 27 | `line_27` | `STRING` | 列表 |
| 输出 28 | `line_28` | `STRING` | 列表 |
| 输出 29 | `line_29` | `STRING` | 列表 |
| 输出 30 | `line_30` | `STRING` | 列表 |
| 输出 31 | `line_31` | `STRING` | 列表 |
| 输出 32 | `line_32` | `STRING` | 列表 |
| 输出 33 | `line_33` | `STRING` | 列表 |
| 输出 34 | `line_34` | `STRING` | 列表 |
| 输出 35 | `line_35` | `STRING` | 列表 |
| 输出 36 | `line_36` | `STRING` | 列表 |
| 输出 37 | `line_37` | `STRING` | 列表 |
| 输出 38 | `line_38` | `STRING` | 列表 |
| 输出 39 | `line_39` | `STRING` | 列表 |
| 输出 40 | `line_40` | `STRING` | 列表 |
| 输出 41 | `line_41` | `STRING` | 列表 |
| 输出 42 | `line_42` | `STRING` | 列表 |
| 输出 43 | `line_43` | `STRING` | 列表 |
| 输出 44 | `line_44` | `STRING` | 列表 |
| 输出 45 | `line_45` | `STRING` | 列表 |
| 输出 46 | `line_46` | `STRING` | 列表 |
| 输出 47 | `line_47` | `STRING` | 列表 |
| 输出 48 | `line_48` | `STRING` | 列表 |
| 输出 49 | `line_49` | `STRING` | 列表 |
| 输出 50 | `line_50` | `STRING` | 列表 |

可作为工作流执行终点。

<a name="node-8"></a>

### ♻ Loop (All Lines from input)

工作流标识 `Bjornulf_LoopAllLines`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Loop (All Lines from input)"]
    A["text · STRING"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 列表 |

<a name="node-9"></a>

### ♻ Loop (All Samplers)

工作流标识 `Bjornulf_LoopSamplers`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Loop (All Samplers)"]
    A["sampler_name · COMBO"] -->|必填| N
    N -->|输出| Z["sampler_name · COMBO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 输出 1 | `sampler_name` | `COMBO` | 列表 |

<a name="node-10"></a>

### ♻ Loop (All Schedulers)

工作流标识 `Bjornulf_LoopSchedulers`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Loop (All Schedulers)"]
    A["scheduler · COMBO"] -->|必填| N
    N -->|输出| Z["scheduler · COMBO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 输出 1 | `scheduler` | `COMBO` | 列表 |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
