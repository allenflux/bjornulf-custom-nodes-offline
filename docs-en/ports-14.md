# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🖼📒 Image Note](#node-131) | `Bjornulf_ImageNote` | 0 / 5 | `STRING` |
| [🖼🔍 Image Details](#node-132) | `Bjornulf_ImageDetails` | 1 / 0 | `INT` · `BOOL` · `STRING` |
| [🖼🔗 Combine Images](#node-133) | `Bjornulf_CombineImages` | 3 / 0 | `IMAGE` |
| [🖼🖼 Merge Images/Videos 📹📹 (Horizontally)](#node-134) | `Bjornulf_MergeImagesHorizontally` | 2 / 2 | `IMAGE` |
| [🖼🖼 Merge Images/Videos 📹📹 (Vertically)](#node-135) | `Bjornulf_MergeImagesVertically` | 2 / 2 | `IMAGE` |
| [🟩➜▢ Green Screen to Transparency](#node-136) | `Bjornulf_GreenScreenToTransparency` | 2 / 0 | `IMAGE` |
| [🦙 Ollama Job Selector 👇](#node-137) | `Bjornulf_OllamaSystemJobSelector` | 1 / 2 | `OLLAMA_JOB` · `STRING` |
| [🦙 Ollama Persona Selector 👇](#node-138) | `Bjornulf_OllamaSystemPersonaSelector` | 1 / 1 | `OLLAMA_PERSONA` · `STRING` |
| [🦙👁 Ollama Vision](#node-139) | `Bjornulf_OllamaImageVision` | 5 / 2 | `STRING` |
| [🦙👁 Ollama Vision Prompt Selector](#node-140) | `Bjornulf_OllamaVisionPromptSelector` | 1 / 2 | `STRING` |

<a name="node-131"></a>

### 🖼📒 Image Note

Workflow ID `Bjornulf_ImageNote` · Menu `Bjornulf`

![🖼📒 Image Note · wiring diagram](../docs-cn/art/node-131.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `images` | `IMAGE` | Image batch |
| Optional | `image_path` | `STRING` | Text |
| Optional | `note` | `STRING` | Text |
| Optional | `note_2` | `STRING` | Text |
| Optional | `note_3` | `STRING` | Text |
| Output 1 | `image_path` | `STRING` | Text |
| Output 2 | `note` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-132"></a>

### 🖼🔍 Image Details

Workflow ID `Bjornulf_ImageDetails` · Menu `Bjornulf`

![🖼🔍 Image Details · wiring diagram](../docs-cn/art/node-132.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_input` | `IMAGE` | Image batch |
| Output 1 | `WIDTH` | `INT` | Integer |
| Output 2 | `HEIGHT` | `INT` | Integer |
| Output 3 | `HAS_TRANSPARENCY` | `BOOL` | — |
| Output 4 | `ORIENTATION` | `STRING` | Text |
| Output 5 | `TYPE` | `STRING` | Text |
| Output 6 | `ALL` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-133"></a>

### 🖼🔗 Combine Images

Workflow ID `Bjornulf_CombineImages` · Menu `Bjornulf`

![🖼🔗 Combine Images · wiring diagram](../docs-cn/art/node-133.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_of_images` | `INT` | 1 to 50 |
| Required | `all_in_one` | `BOOLEAN` | Boolean |
| Required | `image_1` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-134"></a>

### 🖼🖼 Merge Images/Videos 📹📹 (Horizontally)

Workflow ID `Bjornulf_MergeImagesHorizontally` · Menu `Bjornulf`

![🖼🖼 Merge Images/Videos 📹📹 (Horizontally) · wiring diagram](../docs-cn/art/node-134.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image1` | `IMAGE` | Image batch |
| Required | `image2` | `IMAGE` | Image batch |
| Optional | `image3` | `IMAGE` | Image batch |
| Optional | `image4` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-135"></a>

### 🖼🖼 Merge Images/Videos 📹📹 (Vertically)

Workflow ID `Bjornulf_MergeImagesVertically` · Menu `Bjornulf`

![🖼🖼 Merge Images/Videos 📹📹 (Vertically) · wiring diagram](../docs-cn/art/node-135.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image1` | `IMAGE` | Image batch |
| Required | `image2` | `IMAGE` | Image batch |
| Optional | `image3` | `IMAGE` | Image batch |
| Optional | `image4` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-136"></a>

### 🟩➜▢ Green Screen to Transparency

Workflow ID `Bjornulf_GreenScreenToTransparency` · Menu `Bjornulf`

![🟩➜▢ Green Screen to Transparency · wiring diagram](../docs-cn/art/node-136.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `threshold` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-137"></a>

### 🦙 Ollama Job Selector 👇

Workflow ID `Bjornulf_OllamaSystemJobSelector` · Menu `Bjornulf`

![🦙 Ollama Job Selector 👇 · wiring diagram](../docs-cn/art/node-137.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `selected_prompt` | `COMBO` | Dropdown |
| Optional | `OLLAMA_PERSONA` | `OLLAMA_PERSONA` | Connected input |
| Optional | `custom_prompt_prefix` | `STRING` | Text |
| Output 1 | `OLLAMA_JOB` | `OLLAMA_JOB` | — |
| Output 2 | `prompt_text` | `STRING` | Text |

<a name="node-138"></a>

### 🦙 Ollama Persona Selector 👇

Workflow ID `Bjornulf_OllamaSystemPersonaSelector` · Menu `Bjornulf`

![🦙 Ollama Persona Selector 👇 · wiring diagram](../docs-cn/art/node-138.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `selected_prompt` | `COMBO` | Dropdown |
| Optional | `custom_prompt_prefix` | `STRING` | Text |
| Output 1 | `OLLAMA_PERSONA` | `OLLAMA_PERSONA` | — |
| Output 2 | `prompt_text` | `STRING` | Text |

<a name="node-139"></a>

### 🦙👁 Ollama Vision

Workflow ID `Bjornulf_OllamaImageVision` · Menu `Bjornulf`

![🦙👁 Ollama Vision · wiring diagram](../docs-cn/art/node-139.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `IMAGE` | `IMAGE` | Image batch |
| Required | `OLLAMA_VISION_PROMPT` | `STRING` | Connected input |
| Required | `vram_retention_minutes` | `INT` | 0 to 99 |
| Required | `seed` | `INT` | Integer |
| Required | `answer_single_line` | `BOOLEAN` | Boolean |
| Optional | `OLLAMA_CONFIG` | `OLLAMA_CONFIG` | Connected input |
| Optional | `context` | `STRING` | Text |
| Output 1 | `response` | `STRING` | Text |

<a name="node-140"></a>

### 🦙👁 Ollama Vision Prompt Selector

Workflow ID `Bjornulf_OllamaVisionPromptSelector` · Menu `Bjornulf`

![🦙👁 Ollama Vision Prompt Selector · wiring diagram](../docs-cn/art/node-140.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt_type` | `COMBO` | Dropdown |
| Optional | `prefix_custom_prompt` | `STRING` | Text |
| Optional | `suffix_custom_prompt` | `STRING` | Text |
| Output 1 | `OLLAMA_VISION_PROMPT` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)
