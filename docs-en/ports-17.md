# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-16.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🦙 Ollama Configuration ⚙](#node-161) | `Bjornulf_OllamaConfig` | 2 / 0 | `OLLAMA_CONFIG` |
| [🔛📝 Match 10 Text to Input](#node-162) | `Bjornulf_MatchTextToInput` | 1 / 21 | `*` |

<a name="node-161"></a>

### 🦙 Ollama Configuration ⚙

Workflow ID `Bjornulf_OllamaConfig` · Menu `ollama`

![🦙 Ollama Configuration ⚙ · wiring diagram](../docs-cn/art/node-161.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ollama_url` | `STRING` | Text |
| Required | `model_name` | `STRING` | Text |
| Output 1 | `OLLAMA_CONFIG` | `OLLAMA_CONFIG` | — |

<a name="node-162"></a>

### 🔛📝 Match 10 Text to Input

Workflow ID `Bjornulf_MatchTextToInput` · Menu `text`

![🔛📝 Match 10 Text to Input · wiring diagram](../docs-cn/art/node-162.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_text` | `STRING` | Connected input |
| Optional | `input_1` | `*` | Connected input |
| Optional | `input_2` | `*` | Connected input |
| Optional | `input_3` | `*` | Connected input |
| Optional | `input_4` | `*` | Connected input |
| Optional | `input_5` | `*` | Connected input |
| Optional | `input_6` | `*` | Connected input |
| Optional | `input_7` | `*` | Connected input |
| Optional | `input_8` | `*` | Connected input |
| Optional | `input_9` | `*` | Connected input |
| Optional | `input_10` | `*` | Connected input |
| Optional | `text_1` | `STRING` | Text |
| Optional | `text_2` | `STRING` | Text |
| Optional | `text_3` | `STRING` | Text |
| Optional | `text_4` | `STRING` | Text |
| Optional | `text_5` | `STRING` | Text |
| Optional | `text_6` | `STRING` | Text |
| Optional | `text_7` | `STRING` | Text |
| Optional | `text_8` | `STRING` | Text |
| Optional | `text_9` | `STRING` | Text |
| Optional | `text_10` | `STRING` | Text |
| Optional | `use_regex` | `BOOLEAN` | Boolean |
| Output 1 | `*` | `*` | Wildcard |

[Node index](nodes.md) · [Previous](ports-16.md)
