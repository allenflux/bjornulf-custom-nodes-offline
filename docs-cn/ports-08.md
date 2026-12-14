# Bjornulf\_custom\_nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [💾🖼 Save Image (tmp\_api.png) ⚠️💣](#node-71) | `Bjornulf_SaveTmpImage` | 1 / 0 | 执行终点 |
| [💾🖼📁 Save Image(s) to a folder](#node-72) | `Bjornulf_SaveImageToFolder` | 2 / 0 | `IMAGE` |
| [📊🔍 Text Analyzer](#node-73) | `Bjornulf_TextAnalyzer` | 1 / 0 | `INT` · `STRING` · `FLOAT` |
| [📏 Resize Image](#node-74) | `Bjornulf_ResizeImage` | 3 / 0 | `IMAGE` |
| [📏 Resize Image Percentage](#node-75) | `Bjornulf_ResizeImagePercentage` | 2 / 0 | `IMAGE` · `INT` |
| [📑👈 Select from List](#node-76) | `Bjornulf_ListSelector` | 3 / 0 | `INT` · `STRING` |
| [📒 Note](#node-77) | `Bjornulf_DisplayNote` | 2 / 0 | `*` |
| [📝➜✨ Text to Anything](#node-78) | `Bjornulf_TextToAnything` | 1 / 0 | `*` |
| [📝➜📝 Replace text](#node-79) | `Bjornulf_TextReplace` | 8 / 0 | `STRING` |
| [📝➜🔊 TTS - Text to Speech](#node-80) | `Bjornulf_TextToSpeech` | 7 / 4 | `AUDIO` · `STRING` · `FLOAT` |

<a name="node-71"></a>

### 💾🖼 Save Image (tmp\_api.png) ⚠️💣

工作流标识 `Bjornulf_SaveTmpImage`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Save Image (tmp_api.png)"]
    A["image · IMAGE"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 接线输入 |

可作为工作流执行终点。

<a name="node-72"></a>

### 💾🖼📁 Save Image(s) to a folder

工作流标识 `Bjornulf_SaveImageToFolder`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Save Image(s) to a folder"]
    A["images · IMAGE<br/>folder_name · STRING"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `folder_name` | `STRING` | 文本 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-73"></a>

### 📊🔍 Text Analyzer

工作流标识 `Bjornulf_TextAnalyzer`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Text Analyzer"]
    A["text · STRING"] -->|必填| N
    N -->|输出| Z["number_lines · INT<br/>number_words · INT<br/>number_characters · INT<br/>language · STRING<br/>另有 8 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `number_lines` | `INT` | 整数 |
| 输出 2 | `number_words` | `INT` | 整数 |
| 输出 3 | `number_characters` | `INT` | 整数 |
| 输出 4 | `language` | `STRING` | 文本 |
| 输出 5 | `sentiment` | `STRING` | 文本 |
| 输出 6 | `sentiment_polarity` | `FLOAT` | 浮点数 |
| 输出 7 | `type` | `STRING` | 文本 |
| 输出 8 | `character` | `STRING` | 文本 |
| 输出 9 | `sentence` | `STRING` | 文本 |
| 输出 10 | `subject` | `STRING` | 文本 |
| 输出 11 | `action` | `STRING` | 文本 |
| 输出 12 | `target` | `STRING` | 文本 |

<a name="node-74"></a>

### 📏 Resize Image

工作流标识 `Bjornulf_ResizeImage`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Resize Image"]
    A["image · IMAGE<br/>width · INT<br/>height · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `width` | `INT` | 整数 |
| 必填 | `height` | `INT` | 整数 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-75"></a>

### 📏 Resize Image Percentage

工作流标识 `Bjornulf_ResizeImagePercentage`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Resize Image Percentage"]
    A["image · IMAGE<br/>percentage · INT"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>width · INT<br/>height · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `percentage` | `INT` | 1 ～ 1000 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `width` | `INT` | 整数 |
| 输出 3 | `height` | `INT` | 整数 |

可作为工作流执行终点。

<a name="node-76"></a>

### 📑👈 Select from List

工作流标识 `Bjornulf_ListSelector`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Select from List"]
    A["input_LIST · STRING<br/>selection · INT<br/>delimiter · STRING"] -->|必填| N
    N -->|输出| Z["selected_element_INT · INT<br/>selected_element_STRING · STRING<br/>list_length_INT · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_LIST` | `STRING` | 接线输入 |
| 必填 | `selection` | `INT` | 1 ～ 9999 |
| 必填 | `delimiter` | `STRING` | 文本 |
| 输出 1 | `selected_element_INT` | `INT` | 整数 |
| 输出 2 | `selected_element_STRING` | `STRING` | 文本 |
| 输出 3 | `list_length_INT` | `INT` | 整数 |

<a name="node-77"></a>

### 📒 Note

工作流标识 `Bjornulf_DisplayNote`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Note"]
    A["any · *<br/>display_text · STRING"] -->|必填| N
    N -->|输出| Z["any · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any` | `*` | 接线输入 |
| 必填 | `display_text` | `STRING` | 文本 |
| 输出 1 | `any` | `*` | 通配类型 |

<a name="node-78"></a>

### 📝➜✨ Text to Anything

工作流标识 `Bjornulf_TextToAnything`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Text to Anything"]
    A["text · STRING"] -->|必填| N
    N -->|输出| Z["anything · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 输出 1 | `anything` | `*` | 通配类型 |

<a name="node-79"></a>

### 📝➜📝 Replace text

工作流标识 `Bjornulf_TextReplace`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Replace text"]
    A["input_text · STRING<br/>search_text · STRING<br/>replace_text · STRING<br/>replace_count · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_text` | `STRING` | 接线输入 |
| 必填 | `search_text` | `STRING` | 文本 |
| 必填 | `replace_text` | `STRING` | 文本 |
| 必填 | `replace_count` | `INT` | 0 ～ 1000 |
| 必填 | `use_regex` | `BOOLEAN` | 布尔值 |
| 必填 | `case_sensitive` | `BOOLEAN` | 布尔值 |
| 必填 | `trim_whitespace` | `COMBO` | 下拉选项 |
| 必填 | `multiline_regex` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-80"></a>

### 📝➜🔊 TTS - Text to Speech

工作流标识 `Bjornulf_TextToSpeech`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["TTS - Text to Speech"]
    A["text · STRING<br/>language · COMBO<br/>speaker_wav · STRING<br/>autoplay · BOOLEAN<br/>另有 3 项"] -->|必填| N
    B["connect_to_workflow · *<br/>TTS_URL<br/>TTS_LANGUAGE<br/>TTS_SPEAKER"] -->|可选| N
    N -->|输出| Z["AUDIO<br/>audio_path · STRING<br/>audio_full_path · STRING<br/>audio_duration · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 必填 | `speaker_wav` | `STRING` | 文本 |
| 必填 | `autoplay` | `BOOLEAN` | 布尔值 |
| 必填 | `save_audio` | `BOOLEAN` | 布尔值 |
| 必填 | `overwrite` | `BOOLEAN` | 布尔值 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `connect_to_workflow` | `*` | 接线输入 |
| 可选 | `TTS_URL` | `TTS_URL` | 接线输入 |
| 可选 | `TTS_LANGUAGE` | `TTS_LANGUAGE` | 接线输入 |
| 可选 | `TTS_SPEAKER` | `TTS_SPEAKER` | 接线输入 |
| 输出 1 | `AUDIO` | `AUDIO` | 音频 |
| 输出 2 | `audio_path` | `STRING` | 文本 |
| 输出 3 | `audio_full_path` | `STRING` | 文本 |
| 输出 4 | `audio_duration` | `FLOAT` | 浮点数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
