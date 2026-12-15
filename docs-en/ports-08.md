# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [💾🖼 Save Image (tmp\_api.png) ⚠️💣](#node-71) | `Bjornulf_SaveTmpImage` | 1 / 0 | Output node |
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

Workflow ID `Bjornulf_SaveTmpImage` · Menu `Bjornulf`

![💾🖼 Save Image (tmp_api.png) ⚠️💣 · wiring diagram](../docs-cn/art/node-071.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Connected input |

This node can serve as a workflow output.

<a name="node-72"></a>

### 💾🖼📁 Save Image(s) to a folder

Workflow ID `Bjornulf_SaveImageToFolder` · Menu `Bjornulf`

![💾🖼📁 Save Image(s) to a folder · wiring diagram](../docs-cn/art/node-072.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `folder_name` | `STRING` | Text |
| Output 1 | `images` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-73"></a>

### 📊🔍 Text Analyzer

Workflow ID `Bjornulf_TextAnalyzer` · Menu `Bjornulf`

![📊🔍 Text Analyzer · wiring diagram](../docs-cn/art/node-073.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Output 1 | `number_lines` | `INT` | Integer |
| Output 2 | `number_words` | `INT` | Integer |
| Output 3 | `number_characters` | `INT` | Integer |
| Output 4 | `language` | `STRING` | Text |
| Output 5 | `sentiment` | `STRING` | Text |
| Output 6 | `sentiment_polarity` | `FLOAT` | Float |
| Output 7 | `type` | `STRING` | Text |
| Output 8 | `character` | `STRING` | Text |
| Output 9 | `sentence` | `STRING` | Text |
| Output 10 | `subject` | `STRING` | Text |
| Output 11 | `action` | `STRING` | Text |
| Output 12 | `target` | `STRING` | Text |

<a name="node-74"></a>

### 📏 Resize Image

Workflow ID `Bjornulf_ResizeImage` · Menu `Bjornulf`

![📏 Resize Image · wiring diagram](../docs-cn/art/node-074.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `width` | `INT` | Integer |
| Required | `height` | `INT` | Integer |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-75"></a>

### 📏 Resize Image Percentage

Workflow ID `Bjornulf_ResizeImagePercentage` · Menu `Bjornulf`

![📏 Resize Image Percentage · wiring diagram](../docs-cn/art/node-075.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `percentage` | `INT` | 1 to 1000 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `width` | `INT` | Integer |
| Output 3 | `height` | `INT` | Integer |

This node can serve as a workflow output.

<a name="node-76"></a>

### 📑👈 Select from List

Workflow ID `Bjornulf_ListSelector` · Menu `Bjornulf`

![📑👈 Select from List · wiring diagram](../docs-cn/art/node-076.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_LIST` | `STRING` | Connected input |
| Required | `selection` | `INT` | 1 to 9999 |
| Required | `delimiter` | `STRING` | Text |
| Output 1 | `selected_element_INT` | `INT` | Integer |
| Output 2 | `selected_element_STRING` | `STRING` | Text |
| Output 3 | `list_length_INT` | `INT` | Integer |

<a name="node-77"></a>

### 📒 Note

Workflow ID `Bjornulf_DisplayNote` · Menu `Bjornulf`

![📒 Note · wiring diagram](../docs-cn/art/node-077.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `any` | `*` | Connected input |
| Required | `display_text` | `STRING` | Text |
| Output 1 | `any` | `*` | Wildcard |

<a name="node-78"></a>

### 📝➜✨ Text to Anything

Workflow ID `Bjornulf_TextToAnything` · Menu `Bjornulf`

![📝➜✨ Text to Anything · wiring diagram](../docs-cn/art/node-078.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Output 1 | `anything` | `*` | Wildcard |

<a name="node-79"></a>

### 📝➜📝 Replace text

Workflow ID `Bjornulf_TextReplace` · Menu `Bjornulf`

![📝➜📝 Replace text · wiring diagram](../docs-cn/art/node-079.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_text` | `STRING` | Connected input |
| Required | `search_text` | `STRING` | Text |
| Required | `replace_text` | `STRING` | Text |
| Required | `replace_count` | `INT` | 0 to 1000 |
| Required | `use_regex` | `BOOLEAN` | Boolean |
| Required | `case_sensitive` | `BOOLEAN` | Boolean |
| Required | `trim_whitespace` | `COMBO` | Dropdown |
| Required | `multiline_regex` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-80"></a>

### 📝➜🔊 TTS - Text to Speech

Workflow ID `Bjornulf_TextToSpeech` · Menu `Bjornulf`

![📝➜🔊 TTS - Text to Speech · wiring diagram](../docs-cn/art/node-080.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `language` | `COMBO` | Dropdown |
| Required | `speaker_wav` | `STRING` | Text |
| Required | `autoplay` | `BOOLEAN` | Boolean |
| Required | `save_audio` | `BOOLEAN` | Boolean |
| Required | `overwrite` | `BOOLEAN` | Boolean |
| Required | `seed` | `INT` | Integer |
| Optional | `connect_to_workflow` | `*` | Connected input |
| Optional | `TTS_URL` | `TTS_URL` | Connected input |
| Optional | `TTS_LANGUAGE` | `TTS_LANGUAGE` | Connected input |
| Optional | `TTS_SPEAKER` | `TTS_SPEAKER` | Connected input |
| Output 1 | `AUDIO` | `AUDIO` | Audio |
| Output 2 | `audio_path` | `STRING` | Text |
| Output 3 | `audio_full_path` | `STRING` | Text |
| Output 4 | `audio_duration` | `FLOAT` | Float |

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)
