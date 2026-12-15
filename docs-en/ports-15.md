# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🦙💬 Ollama Talk](#node-141) | `Bjornulf_OllamaTalk` | 7 / 3 | `STRING` |
| [🧑📝 Character Description Generator](#node-142) | `Bjornulf_CharacterDescriptionGenerator` | 1 / 0 | `STRING` |
| [🧹 Free VRAM hack](#node-143) | `Bjornulf_FreeVRAM` | 1 / 0 | `*` |
| [🩷 Empty Latent Selector](#node-144) | `Bjornulf_LatentResolutionSelector` | 2 / 0 | `LATENT` |
| [📝➜🔊 Kokoro - Text to Speech](#node-145) | `Bjornulf_KokoroTTS` | 8 / 1 | `AUDIO` · `STRING` · `FLOAT` |
| [☁🎨 API Image Generator (CivitAI) 🎨☁](#node-146) | `Bjornulf_APIGenerateCivitAI` | 10 / 5 | `IMAGE` · `STRING` |
| [☁👑 Add Lora (API ONLY - CivitAI) 👑☁](#node-147) | `Bjornulf_APIGenerateCivitAIAddLORA` | 2 / 1 | `add_LORA` |
| [📥🕑🤖 Load CivitAI Links](#node-148) | `Bjornulf_LoadCivitAILinks` | 4 / 1 | `IMAGE` · `STRING` |
| [📌🅰️ Set Variable from Text](#node-149) | `Bjornulf_TextToVariable` | 2 / 0 | `STRING` |
| [📥🖼 Load Image Base64 (Transparency)](#node-150) | `Bjornulf_loadImageBase64Transparency` | 1 / 0 | `IMAGE` · `MASK` |

<a name="node-141"></a>

### 🦙💬 Ollama Talk

Workflow ID `Bjornulf_OllamaTalk` · Menu `Bjornulf`

![🦙💬 Ollama Talk · wiring diagram](../docs-cn/art/node-141.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `user_prompt` | `STRING` | Text |
| Required | `seed` | `INT` | Integer |
| Required | `max_tokens` | `INT` | 1 to 4096 |
| Required | `vram_retention_minutes` | `INT` | 0 to 99 |
| Required | `answer_single_line` | `BOOLEAN` | Boolean |
| Required | `waiting_for_prompt` | `BOOLEAN` | Boolean |
| Required | `use_context_file` | `BOOLEAN` | Boolean |
| Optional | `OLLAMA_CONFIG` | `OLLAMA_CONFIG` | Connected input |
| Optional | `context` | `STRING` | Connected input |
| Optional | `OLLAMA_JOB` | `OLLAMA_JOB` | Connected input |
| Output 1 | `ollama_response` | `STRING` | Text |
| Output 2 | `updated_context` | `STRING` | Text |
| Output 3 | `system_prompt` | `STRING` | Text |

<a name="node-142"></a>

### 🧑📝 Character Description Generator

Workflow ID `Bjornulf_CharacterDescriptionGenerator` · Menu `Bjornulf`

![🧑📝 Character Description Generator · wiring diagram](../docs-cn/art/node-142.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `character_file` | `COMBO` | Dropdown |
| Output 1 | `sentences` | `STRING` | Text |
| Output 2 | `words` | `STRING` | Text |
| Output 3 | `name` | `STRING` | Text |

<a name="node-143"></a>

### 🧹 Free VRAM hack

Workflow ID `Bjornulf_FreeVRAM` · Menu `Bjornulf`

![🧹 Free VRAM hack · wiring diagram](../docs-cn/art/node-143.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anything` | `*` | Wildcard |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-144"></a>

### 🩷 Empty Latent Selector

Workflow ID `Bjornulf_LatentResolutionSelector` · Menu `Bjornulf`

![🩷 Empty Latent Selector · wiring diagram](../docs-cn/art/node-144.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `resolution_preset` | `COMBO` | Dropdown |
| Required | `batch_size` | `INT` | 1 to 64 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-145"></a>

### 📝➜🔊 Kokoro - Text to Speech

Workflow ID `Bjornulf_KokoroTTS` · Menu `Bjornulf/Kokoro`

![📝➜🔊 Kokoro - Text to Speech · wiring diagram](../docs-cn/art/node-145.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `voice` | `COMBO` | Dropdown |
| Required | `language` | `COMBO` | Dropdown |
| Required | `speed` | `FLOAT` | 0.5 to 2.0 |
| Required | `autoplay` | `BOOLEAN` | Boolean |
| Required | `save_audio` | `BOOLEAN` | Boolean |
| Required | `overwrite` | `BOOLEAN` | Boolean |
| Required | `seed` | `INT` | Integer |
| Optional | `connect_to_workflow` | `*` | Connected input |
| Output 1 | `AUDIO` | `AUDIO` | Audio |
| Output 2 | `audio_path` | `STRING` | Text |
| Output 3 | `audio_full_path` | `STRING` | Text |
| Output 4 | `audio_duration` | `FLOAT` | Float |

<a name="node-146"></a>

### ☁🎨 API Image Generator (CivitAI) 🎨☁

Workflow ID `Bjornulf_APIGenerateCivitAI` · Menu `Civitai`

![☁🎨 API Image Generator (CivitAI) 🎨☁ · wiring diagram](../docs-cn/art/node-146.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_token` | `STRING` | Text |
| Required | `prompt` | `STRING` | Text |
| Required | `negative_prompt` | `STRING` | Text |
| Required | `width` | `INT` | 128 to 1024 |
| Required | `height` | `INT` | 128 to 1024 |
| Required | `steps` | `INT` | 1 to 50 |
| Required | `cfg_scale` | `FLOAT` | 1.0 to 30.0 |
| Required | `seed` | `INT` | Integer |
| Required | `number_of_images` | `INT` | 1 to 10 |
| Required | `timeout` | `INT` | 60 to 1800 |
| Optional | `model_urn` | `STRING` | Text |
| Optional | `add_LORA` | `STRING` | Text |
| Optional | `DO_NOT_WAIT` | `BOOLEAN` | Boolean |
| Optional | `links_file` | `STRING` | Text |
| Optional | `LIST_from_style_selector` | `STRING` | Text |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `generation_info` | `STRING` | Text |

<a name="node-147"></a>

### ☁👑 Add Lora (API ONLY - CivitAI) 👑☁

Workflow ID `Bjornulf_APIGenerateCivitAIAddLORA` · Menu `Civitai`

![☁👑 Add Lora (API ONLY - CivitAI) 👑☁ · wiring diagram](../docs-cn/art/node-147.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora_urn` | `STRING` | Text |
| Required | `strength` | `FLOAT` | 0.0 to 2.0 |
| Optional | `add_LORA` | `add_LORA` | Connected input |
| Output 1 | `add_LORA` | `add_LORA` | — |

<a name="node-148"></a>

### 📥🕑🤖 Load CivitAI Links

Workflow ID `Bjornulf_LoadCivitAILinks` · Menu `Civitai`

![📥🕑🤖 Load CivitAI Links · wiring diagram](../docs-cn/art/node-148.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_token` | `STRING` | Text |
| Required | `links_file_path` | `STRING` | Text |
| Required | `selected_file` | `COMBO` | Dropdown |
| Required | `direct_links` | `STRING` | Text |
| Optional | `auto_save` | `BOOLEAN` | Boolean |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `status_info` | `STRING` | Text |
| Output 3 | `LIST_style` | `STRING` | List |

<a name="node-149"></a>

### 📌🅰️ Set Variable from Text

Workflow ID `Bjornulf_TextToVariable` · Menu `Custom`

![📌🅰️ Set Variable from Text · wiring diagram](../docs-cn/art/node-149.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `variable_name` | `STRING` | Text |
| Required | `text_value` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-150"></a>

### 📥🖼 Load Image Base64 (Transparency)

Workflow ID `Bjornulf_loadImageBase64Transparency` · Menu `EasyUse/Image/LoadImage`

![📥🖼 Load Image Base64 (Transparency) · wiring diagram](../docs-cn/art/node-150.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base64_data` | `STRING` | Text |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)
