# Bjornulf\_custom\_nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [🦙 Ollama Configuration ⚙](#node-161) | `Bjornulf_OllamaConfig` | 2 / 0 | `OLLAMA_CONFIG` |
| [🔛📝 Match 10 Text to Input](#node-162) | `Bjornulf_MatchTextToInput` | 1 / 21 | `*` |

<a name="node-161"></a>

### 🦙 Ollama Configuration ⚙

工作流标识 `Bjornulf_OllamaConfig`　·　菜单 `ollama`

```mermaid
flowchart LR
    N["Ollama Configuration"]
    A["ollama_url · STRING<br/>model_name · STRING"] -->|必填| N
    N -->|输出| Z["OLLAMA_CONFIG"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ollama_url` | `STRING` | 文本 |
| 必填 | `model_name` | `STRING` | 文本 |
| 输出 1 | `OLLAMA_CONFIG` | `OLLAMA_CONFIG` | — |

<a name="node-162"></a>

### 🔛📝 Match 10 Text to Input

工作流标识 `Bjornulf_MatchTextToInput`　·　菜单 `text`

```mermaid
flowchart LR
    N["Match 10 Text to Input"]
    A["input_text · STRING"] -->|必填| N
    B["input_1 · *<br/>input_2 · *<br/>input_3 · *<br/>input_4 · *<br/>另有 17 项"] -->|可选| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_text` | `STRING` | 接线输入 |
| 可选 | `input_1` | `*` | 接线输入 |
| 可选 | `input_2` | `*` | 接线输入 |
| 可选 | `input_3` | `*` | 接线输入 |
| 可选 | `input_4` | `*` | 接线输入 |
| 可选 | `input_5` | `*` | 接线输入 |
| 可选 | `input_6` | `*` | 接线输入 |
| 可选 | `input_7` | `*` | 接线输入 |
| 可选 | `input_8` | `*` | 接线输入 |
| 可选 | `input_9` | `*` | 接线输入 |
| 可选 | `input_10` | `*` | 接线输入 |
| 可选 | `text_1` | `STRING` | 文本 |
| 可选 | `text_2` | `STRING` | 文本 |
| 可选 | `text_3` | `STRING` | 文本 |
| 可选 | `text_4` | `STRING` | 文本 |
| 可选 | `text_5` | `STRING` | 文本 |
| 可选 | `text_6` | `STRING` | 文本 |
| 可选 | `text_7` | `STRING` | 文本 |
| 可选 | `text_8` | `STRING` | 文本 |
| 可选 | `text_9` | `STRING` | 文本 |
| 可选 | `text_10` | `STRING` | 文本 |
| 可选 | `use_regex` | `BOOLEAN` | 布尔值 |
| 输出 1 | `*` | `*` | 通配类型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)
