# Bjornulf Custom Nodes · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [BFL API](#group-1) (1)
- [Bjornulf](#group-2) (143)
- [Bjornulf/Kokoro](#group-3) (1)
- [Civitai](#group-4) (3)
- [Custom](#group-5) (1)
- [EasyUse/Image/LoadImage](#group-6) (1)
- [FalAI](#group-7) (1)
- [OpenAI API](#group-8) (1)
- [Utilities/Math](#group-9) (1)
- [audio](#group-10) (2)
- [image](#group-11) (4)
- [image/upscaling](#group-12) (1)
- [ollama](#group-13) (1)
- [text](#group-14) (1)

</details>

<a name="group-1"></a>

### BFL API

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [☁🎨 API Image Generator (Black Forest Labs - Flux) 🎨☁](ports-01.md#node-1) | `Bjornulf_APIGenerateFlux` | 7 / 7 | `IMAGE` |

<a name="group-2"></a>

### Bjornulf

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [⏸️ Paused. Resume or Stop, Pick 👇](ports-01.md#node-2) | `Bjornulf_PauseResume` | 2 / 0 | `*` |
| [⏸️ Paused. Select input, Pick 👇](ports-01.md#node-3) | `Bjornulf_PickInput` | 2 / 0 | `*` |
| [▢➜⬛ Remove image Transparency (alpha)](ports-01.md#node-4) | `Bjornulf_RemoveTransparency` | 3 / 0 | `IMAGE` |
| [☁🎨 API Image Generator (Stability - Stable Diffusion) 🎨☁](ports-01.md#node-5) | `Bjornulf_APIGenerateStability` | 2 / 5 | `IMAGE` |
| [♻ Loop](ports-01.md#node-6) | `Bjornulf_LoopBasicBatch` | 2 / 1 | `*` |
| [♻ Loop (All Lines from input 🔗 combine by lines)](ports-01.md#node-7) | `Bjornulf_CombineTextsByLines` | 2 / 0 | `STRING` |
| [♻ Loop (All Lines from input)](ports-01.md#node-8) | `Bjornulf_LoopAllLines` | 1 / 0 | `STRING` |
| [♻ Loop (All Samplers)](ports-01.md#node-9) | `Bjornulf_LoopSamplers` | 1 / 0 | `COMBO` |
| [♻ Loop (All Schedulers)](ports-01.md#node-10) | `Bjornulf_LoopSchedulers` | 1 / 0 | `COMBO` |
| [♻ Loop (Float)](ports-02.md#node-11) | `Bjornulf_LoopFloat` | 3 / 0 | `FLOAT` |
| [♻ Loop (Integer)](ports-02.md#node-12) | `Bjornulf_LoopInteger` | 3 / 0 | `INT` |
| [♻ Loop (Model+Clip+Vae)](ports-02.md#node-13) | `Bjornulf_LoopModelClipVae` | 7 / 0 | `MODEL` · `CLIP` · `VAE` |
| [♻ Loop (My combos Sampler⚔Scheduler)](ports-02.md#node-14) | `Bjornulf_LoopCombosSamplersSchedulers` | 1 / 0 | `COMBO` |
| [♻ Loop (Texts)](ports-02.md#node-15) | `Bjornulf_LoopTexts` | 1 / 0 | `STRING` |
| [♻ Loop (✒🗔🅰️ Advanced Write Text)](ports-02.md#node-16) | `Bjornulf_LoopWriteText` | 1 / 1 | `STRING` |
| [♻ Loop Load checkpoint (Model Selector)](ports-02.md#node-17) | `Bjornulf_LoopModelSelector` | 1 / 10 | `MODEL` · `CLIP` · `VAE` … |
| [♻🌄📝 List Looper (Text Generator Scenes)](ports-02.md#node-18) | `Bjornulf_ListLooperScene` | 6 / 0 | `*` |
| [♻🎨📝 List Looper (Text Generator Styles)](ports-02.md#node-19) | `Bjornulf_ListLooperStyle` | 6 / 0 | `*` |
| [♻🎲 Loop Random Seed](ports-02.md#node-20) | `Bjornulf_LoopRandomSeed` | 2 / 0 | `INT` |
| [♻👑 Loop Lora Selector](ports-03.md#node-21) | `Bjornulf_LoopLoraSelector` | 3 / 60 | `MODEL` · `CLIP` · `STRING` |
| [♻👗 List Looper (Text Generator Outfits Female)](ports-03.md#node-22) | `Bjornulf_ListLooperOutfitFemale` | 18 / 0 | `*` |
| [♻👚 List Looper (Text Generator Outfits Male)](ports-03.md#node-23) | `Bjornulf_ListLooperOutfitMale` | 16 / 0 | `*` |
| [♻👨‍🦰👩‍🦰👾 List Looper (Text Generator Characters)](ports-03.md#node-24) | `Bjornulf_ListLooperCharacter` | 23 / 0 | `*` |
| [♻📑 Loop Sequential (input Lines)](ports-03.md#node-25) | `Bjornulf_LoopLinesSequential` | 2 / 0 | `STRING` · `INT` |
| [♻📑 Loop Sequential (Integer)](ports-03.md#node-26) | `Bjornulf_LoopIntegerSequential` | 3 / 0 | `INT` |
| [♻🔥📝 List Looper (Text Generator)](ports-03.md#node-27) | `Bjornulf_ListLooper` | 4 / 0 | `*` |
| [♻🖼 Loop (Images)](ports-03.md#node-28) | `Bjornulf_LoopImages` | 1 / 0 | `IMAGE` |
| [⚙📹 FFmpeg Configuration 📹⚙](ports-03.md#node-29) | `Bjornulf_FFmpegConfig` | 17 / 0 | `STRING` |
| [✒ Write Text](ports-03.md#node-30) | `Bjornulf_WriteText` | 1 / 0 | `STRING` |
| [✒👉 Write Pick Me Chain](ports-04.md#node-31) | `Bjornulf_WriteTextPickMeChain` | 2 / 1 | `STRING` |
| [✒🗔🅰️ Advanced Write Text](ports-04.md#node-32) | `Bjornulf_WriteTextAdvanced` | 1 / 2 | `STRING` |
| [✨➜📝 Anything to Text](ports-04.md#node-33) | `Bjornulf_AnythingToText` | 1 / 0 | `STRING` |
| [✨➜🔢 Anything to Float](ports-04.md#node-34) | `Bjornulf_AnythingToFloat` | 1 / 0 | `FLOAT` |
| [✨➜🔢 Anything to Int](ports-04.md#node-35) | `Bjornulf_AnythingToInt` | 1 / 0 | `INT` |
| [🌄📝 Text Generator (Scene)](ports-04.md#node-36) | `Bjornulf_TextGeneratorScene` | 6 / 0 | `GEN_SCENE,STRING` |
| [🌎✒👉 Global Write Pick Me](ports-04.md#node-37) | `Bjornulf_WriteTextPickMeGlobal` | 3 / 0 | `STRING` |
| [🌎🎲 Global Seed Manager](ports-04.md#node-38) | `Bjornulf_GlobalSeedManager` | 1 / 0 | `INT` · `STRING` |
| [🌎📥 Load Global Pick Me](ports-04.md#node-39) | `Bjornulf_LoadTextPickMeGlobal` | 1 / 0 | `STRING` |
| [🎨📜 Style Selector (🎲 or ♻ or ♻📑) + Civitai urn](ports-04.md#node-40) | `Bjornulf_StyleSelector` | 8 / 0 | `STRING` |
| [🎨📝 Text Generator (Style)](ports-05.md#node-41) | `Bjornulf_TextGeneratorStyle` | 8 / 0 | `GEN_STYLE,STRING` |
| [🎲 Random (Model+Clip+Vae)](ports-05.md#node-42) | `Bjornulf_RandomModelClipVae` | 8 / 0 | `MODEL` · `CLIP` · `VAE` |
| [🎲 Random (Texts)](ports-05.md#node-43) | `Bjornulf_RandomTexts` | 3 / 0 | `STRING` |
| [🎲 Random Float](ports-05.md#node-44) | `Bjornulf_RandomFloatNode` | 3 / 0 | `FLOAT` · `STRING` |
| [🎲 Random Integer](ports-05.md#node-45) | `Bjornulf_RandomIntNode` | 3 / 0 | `INT` · `STRING` |
| [🎲 Random line from input](ports-05.md#node-46) | `Bjornulf_RandomLineFromInput` | 2 / 0 | `STRING` |
| [🎲 Random Load checkpoint (Model Selector)](ports-05.md#node-47) | `Bjornulf_RandomModelSelector` | 1 / 11 | `MODEL` · `CLIP` · `VAE` … |
| [🎲👑 Random Lora Selector](ports-05.md#node-48) | `Bjornulf_RandomLoraSelector` | 5 / 11 | `MODEL` · `CLIP` · `STRING` |
| [🎲🖼 Random Image](ports-05.md#node-49) | `Bjornulf_RandomImage` | 1 / 0 | `IMAGE` |
| [👁 Show (Float)](ports-05.md#node-50) | `Bjornulf_ShowFloat` | 1 / 0 | Output node |
| [👁 Show (Int)](ports-06.md#node-51) | `Bjornulf_ShowInt` | 1 / 0 | Output node |
| [👁 Show (JSON)](ports-06.md#node-52) | `Bjornulf_ShowJson` | 1 / 0 | Output node |
| [👁 Show (String/Text)](ports-06.md#node-53) | `Bjornulf_ShowStringText` | 1 / 0 | Output node |
| [👁 Show (Text, Int, Float)](ports-06.md#node-54) | `Bjornulf_ShowText` | 1 / 0 | Output node |
| [👑 Combine Loras, Lora stack](ports-06.md#node-55) | `Bjornulf_AllLoraSelector` | 3 / 60 | `MODEL` · `CLIP` · `STRING` |
| [👗 Text Generator (Outfit Female)](ports-06.md#node-56) | `Bjornulf_TextGeneratorOutfitFemale` | 28 / 0 | `GEN_OUTFIT,STRING` |
| [👚 Text Generator (Outfit Male)](ports-06.md#node-57) | `Bjornulf_TextGeneratorOutfitMale` | 24 / 0 | `GEN_OUTFIT,STRING` |
| [👨‍🦰📝 Text Generator (Character Male)](ports-06.md#node-58) | `Bjornulf_TextGeneratorCharacterMale` | 16 / 3 | `GEN_CHARACTER,STRING` |
| [👩‍🦰📝 Text Generator (Character Female)](ports-06.md#node-59) | `Bjornulf_TextGeneratorCharacterFemale` | 17 / 3 | `GEN_CHARACTER,STRING` |
| [👺➜▢ Convert mask to rectangle](ports-06.md#node-60) | `Bjornulf_BoundingRectangleMask` | 5 / 0 | `MASK` |
| [👺➜▢ Convert mask to rectangle (with Blur)](ports-07.md#node-61) | `Bjornulf_BoundingRectangleMaskBlur` | 10 / 0 | `MASK` |
| [👺🔪 Largest Mask Only](ports-07.md#node-62) | `Bjornulf_LargestMaskOnly` | 2 / 0 | `MASK` |
| [👾📝 Text Generator (Character Creature)](ports-07.md#node-63) | `Bjornulf_TextGeneratorCharacterCreature` | 14 / 1 | `GEN_CHARACTER,STRING` |
| [💃🕺📝 Text Generator (Character Pose)](ports-07.md#node-64) | `Bjornulf_TextGeneratorCharacterPose` | 14 / 2 | `GEN_POSE,STRING` |
| [💾 Huggingface Downloader](ports-07.md#node-65) | `Bjornulf_HuggingFaceDownloader` | 4 / 1 | `STRING` |
| [💾 Save Text](ports-07.md#node-66) | `Bjornulf_SaveText` | 2 / 0 | `STRING` |
| [💾🅰️ Save Global Variables](ports-07.md#node-67) | `Bjornulf_SaveGlobalVariables` | 2 / 1 | `STRING` |
| [💾📹 Save Video (tmp\_api.mp4/mkv/webm) ⚠️💣](ports-07.md#node-68) | `Bjornulf_SaveTmpVideo` | 1 / 0 | Output node |
| [💾🔊 Save Audio (tmp\_api.wav/mp3) ⚠️💣](ports-07.md#node-69) | `Bjornulf_SaveTmpAudio` | 0 / 2 | Output node |
| [💾🖼 Save Image (exact path, exact name) ⚠️💣](ports-07.md#node-70) | `Bjornulf_SaveImagePath` | 2 / 0 | Output node |
| [💾🖼 Save Image (tmp\_api.png) ⚠️💣](ports-08.md#node-71) | `Bjornulf_SaveTmpImage` | 1 / 0 | Output node |
| [💾🖼📁 Save Image(s) to a folder](ports-08.md#node-72) | `Bjornulf_SaveImageToFolder` | 2 / 0 | `IMAGE` |
| [📊🔍 Text Analyzer](ports-08.md#node-73) | `Bjornulf_TextAnalyzer` | 1 / 0 | `INT` · `STRING` · `FLOAT` |
| [📏 Resize Image](ports-08.md#node-74) | `Bjornulf_ResizeImage` | 3 / 0 | `IMAGE` |
| [📏 Resize Image Percentage](ports-08.md#node-75) | `Bjornulf_ResizeImagePercentage` | 2 / 0 | `IMAGE` · `INT` |
| [📑👈 Select from List](ports-08.md#node-76) | `Bjornulf_ListSelector` | 3 / 0 | `INT` · `STRING` |
| [📒 Note](ports-08.md#node-77) | `Bjornulf_DisplayNote` | 2 / 0 | `*` |
| [📝➜✨ Text to Anything](ports-08.md#node-78) | `Bjornulf_TextToAnything` | 1 / 0 | `*` |
| [📝➜📝 Replace text](ports-08.md#node-79) | `Bjornulf_TextReplace` | 8 / 0 | `STRING` |
| [📝➜🔊 TTS - Text to Speech](ports-08.md#node-80) | `Bjornulf_TextToSpeech` | 7 / 4 | `AUDIO` · `STRING` · `FLOAT` |
| [📝👈 Model-Clip-Vae selector (🎲 or ♻ or ♻📑)](ports-09.md#node-81) | `Bjornulf_ModelClipVaeSelector` | 13 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📝👈🅰️ Line selector (🎲 or ♻ or ♻📑)](ports-09.md#node-82) | `Bjornulf_LineSelector` | 7 / 1 | `STRING` · `INT` |
| [📝🔪 Text split in 10](ports-09.md#node-83) | `Bjornulf_TextSplitin10` | 3 / 0 | `STRING` |
| [📝🔪 Text split in 5](ports-09.md#node-84) | `Bjornulf_TextSplitin5` | 3 / 0 | `STRING` |
| [📥 Load checkpoint FLUX Dev (+Download from CivitAi)](ports-09.md#node-85) | `Bjornulf_CivitAIModelSelectorFLUX_D` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint FLUX Schnell (+Download from CivitAi)](ports-09.md#node-86) | `Bjornulf_CivitAIModelSelectorFLUX_S` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint Pony (+Download from CivitAi)](ports-09.md#node-87) | `Bjornulf_CivitAIModelSelectorPony` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint SD1.5 (+Download from CivitAi)](ports-09.md#node-88) | `Bjornulf_CivitAIModelSelectorSD15` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint SDXL (+Download from CivitAi)](ports-09.md#node-89) | `Bjornulf_CivitAIModelSelectorSDXL` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load Text From Bjornulf Folder](ports-09.md#node-90) | `Bjornulf_LoadTextFromFolder` | 1 / 0 | `STRING` |
| [📥 Load Text From Path](ports-10.md#node-91) | `Bjornulf_LoadTextFromPath` | 1 / 0 | `STRING` |
| [📥🅰️ Load Global Variables](ports-10.md#node-92) | `Bjornulf_LoadGlobalVariables` | 1 / 3 | `STRING` |
| [📥👑 Load Lora Pony (+Download from CivitAi)](ports-10.md#node-93) | `Bjornulf_CivitAILoraSelectorPONY` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥👑 Load Lora SD1.5 (+Download from CivitAi)](ports-10.md#node-94) | `Bjornulf_CivitAILoraSelectorSD15` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥👑 Load Lora SDXL (+Download from CivitAi)](ports-10.md#node-95) | `Bjornulf_CivitAILoraSelectorSDXL` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥👑 Load Lora with Path](ports-10.md#node-96) | `Bjornulf_LoaderLoraWithPath` | 4 / 1 | `MODEL` · `CLIP` · `STRING` |
| [📥👑📹 Load Lora Hunyuan Video (+Download from CivitAi)](ports-10.md#node-97) | `Bjornulf_CivitAILoraSelectorHunyuan` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥🖼 Load Image with Transparency From Path](ports-10.md#node-98) | `Bjornulf_LoadImageWithTransparencyFromPath` | 1 / 0 | `IMAGE` · `MASK` · `STRING` |
| [📥🖼 Load Image with Transparency ▢](ports-10.md#node-99) | `Bjornulf_LoadImageWithTransparency` | 1 / 0 | `IMAGE` · `MASK` · `STRING` |
| [📥🖼📂 Load Images from output folder](ports-10.md#node-100) | `Bjornulf_LoadImagesFromSelectedFolder` | 1 / 0 | `IMAGE` |
| [📥🖼📒 Image Note (Load image)](ports-11.md#node-101) | `Bjornulf_ImageNoteLoadImage` | 4 / 0 | `IMAGE` · `MASK` · `STRING` |
| [📹 video PingPong](ports-11.md#node-102) | `Bjornulf_VideoPingPong` | 0 / 3 | `IMAGE` |
| [📹➜📹 Convert Video (FFmpeg)](ports-11.md#node-103) | `Bjornulf_ConvertVideo` | 3 / 1 | `STRING` |
| [📹➜🖼 Video Path to Images (Load video)](ports-11.md#node-104) | `Bjornulf_VideoToImagesList` | 3 / 0 | `IMAGE` · `FLOAT` · `INT` |
| [📹👁 Video Preview](ports-11.md#node-105) | `Bjornulf_VideoPreview` | 4 / 2 | Output node |
| [📹🔊 Combine Video + Audio](ports-11.md#node-106) | `Bjornulf_CombineVideoAudio` | 0 / 5 | `STRING` · `FLOAT` · `INT` |
| [📹🔍 Video details (FFmpeg) ⚙](ports-11.md#node-107) | `Bjornulf_VideoDetails` | 3 / 0 | `STRING` · `INT` · `FLOAT` |
| [📹🔗 Concat Videos (FFmpeg)](ports-11.md#node-108) | `Bjornulf_ConcatVideos` | 3 / 1 | `STRING` |
| [📹🔗 Concat Videos from list (FFmpeg)](ports-11.md#node-109) | `Bjornulf_ConcatVideosFromList` | 3 / 1 | `STRING` |
| [🔀 If-Else (input / compare\_with)](ports-11.md#node-110) | `Bjornulf_IfElse` | 4 / 1 | `*` · `STRING` |
| [🔀🎲 Text scrambler (🧑 Character)](ports-12.md#node-111) | `Bjornulf_ScramblerCharacter` | 2 / 13 | `STRING` |
| [🔊 TTS Configuration ⚙](ports-12.md#node-112) | `Bjornulf_XTTSConfig` | 3 / 0 | `TTS_URL` · `TTS_LANGUAGE` · `TTS_SPEAKER` |
| [🔊➜📝 STT - Speech to Text](ports-12.md#node-113) | `Bjornulf_SpeechToText` | 1 / 3 | `STRING` |
| [🔊📹 Audio Video Sync](ports-12.md#node-114) | `Bjornulf_AudioVideoSync` | 2 / 6 | `IMAGE` · `AUDIO` · `STRING` … |
| [🔗 Combine (Texts)](ports-12.md#node-115) | `Bjornulf_CombineTexts` | 2 / 0 | `STRING` |
| [🔛✨ Anything Switch On/Off](ports-12.md#node-116) | `Bjornulf_SwitchAnything` | 2 / 0 | `*` |
| [🔛📝 Text Switch On/Off](ports-12.md#node-117) | `Bjornulf_SwitchText` | 3 / 0 | `STRING` |
| [🔢 Add line numbers](ports-12.md#node-118) | `Bjornulf_AddLineNumbers` | 1 / 0 | `STRING` |
| [🔢🎲 Text with random Seed](ports-12.md#node-119) | `Bjornulf_TextToStringAndSeed` | 2 / 0 | `STRING` · `INT` |
| [🔥📝 Image Text Generator 📝🔥](ports-12.md#node-120) | `Bjornulf_TextGenerator` | 6 / 3 | `STRING` |
| [🔧👨‍🔧📝 Text Generator (Object for Character)](ports-13.md#node-121) | `Bjornulf_TextGeneratorCharacterObject` | 4 / 1 | `GEN_OBJECT,STRING` |
| [🔮 OpenAI Vision Node](ports-13.md#node-122) | `Bjornulf_OpenAIVisionNode` | 4 / 0 | `STRING` |
| [🖼+🖼 Stack two images (Background+Overlay alpha)](ports-13.md#node-123) | `Bjornulf_CombineBackgroundOverlay` | 4 / 1 | `IMAGE` · `MASK` |
| [🖼✂ Cut Image with Mask](ports-13.md#node-124) | `Bjornulf_ImageMaskCutter` | 2 / 0 | `IMAGE` |
| [🖼➜📹 images to video (FFMPEG Save Video)](ports-13.md#node-125) | `Bjornulf_imagesToVideo` | 4 / 3 | `STRING` |
| [🖼➜📹 Images to Video path (tmp video) (FFmpeg)](ports-13.md#node-126) | `Bjornulf_ImagesListToVideo` | 2 / 3 | `STRING` |
| [🖼➜🔲 Image to grayscale (black &amp; white)](ports-13.md#node-127) | `Bjornulf_GrayscaleTransform` | 2 / 0 | `IMAGE` |
| [🖼👁 Preview 1-4 images (compare)](ports-13.md#node-128) | `Bjornulf_FourImageViewer` | 0 / 4 | `IMAGE` |
| [🖼👈 Select an Image, Pick](ports-13.md#node-129) | `Bjornulf_SelectImageFromList` | 2 / 0 | `IMAGE` |
| [🖼💬 Save image for Bjornulf LobeChat](ports-13.md#node-130) | `Bjornulf_SaveBjornulfLobeChat` | 1 / 0 | Output node |
| [🖼📒 Image Note](ports-14.md#node-131) | `Bjornulf_ImageNote` | 0 / 5 | `STRING` |
| [🖼🔍 Image Details](ports-14.md#node-132) | `Bjornulf_ImageDetails` | 1 / 0 | `INT` · `BOOL` · `STRING` |
| [🖼🔗 Combine Images](ports-14.md#node-133) | `Bjornulf_CombineImages` | 3 / 0 | `IMAGE` |
| [🖼🖼 Merge Images/Videos 📹📹 (Horizontally)](ports-14.md#node-134) | `Bjornulf_MergeImagesHorizontally` | 2 / 2 | `IMAGE` |
| [🖼🖼 Merge Images/Videos 📹📹 (Vertically)](ports-14.md#node-135) | `Bjornulf_MergeImagesVertically` | 2 / 2 | `IMAGE` |
| [🟩➜▢ Green Screen to Transparency](ports-14.md#node-136) | `Bjornulf_GreenScreenToTransparency` | 2 / 0 | `IMAGE` |
| [🦙 Ollama Job Selector 👇](ports-14.md#node-137) | `Bjornulf_OllamaSystemJobSelector` | 1 / 2 | `OLLAMA_JOB` · `STRING` |
| [🦙 Ollama Persona Selector 👇](ports-14.md#node-138) | `Bjornulf_OllamaSystemPersonaSelector` | 1 / 1 | `OLLAMA_PERSONA` · `STRING` |
| [🦙👁 Ollama Vision](ports-14.md#node-139) | `Bjornulf_OllamaImageVision` | 5 / 2 | `STRING` |
| [🦙👁 Ollama Vision Prompt Selector](ports-14.md#node-140) | `Bjornulf_OllamaVisionPromptSelector` | 1 / 2 | `STRING` |
| [🦙💬 Ollama Talk](ports-15.md#node-141) | `Bjornulf_OllamaTalk` | 7 / 3 | `STRING` |
| [🧑📝 Character Description Generator](ports-15.md#node-142) | `Bjornulf_CharacterDescriptionGenerator` | 1 / 0 | `STRING` |
| [🧹 Free VRAM hack](ports-15.md#node-143) | `Bjornulf_FreeVRAM` | 1 / 0 | `*` |
| [🩷 Empty Latent Selector](ports-15.md#node-144) | `Bjornulf_LatentResolutionSelector` | 2 / 0 | `LATENT` |

<a name="group-3"></a>

### Bjornulf/Kokoro

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [📝➜🔊 Kokoro - Text to Speech](ports-15.md#node-145) | `Bjornulf_KokoroTTS` | 8 / 1 | `AUDIO` · `STRING` · `FLOAT` |

<a name="group-4"></a>

### Civitai

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [☁🎨 API Image Generator (CivitAI) 🎨☁](ports-15.md#node-146) | `Bjornulf_APIGenerateCivitAI` | 10 / 5 | `IMAGE` · `STRING` |
| [☁👑 Add Lora (API ONLY - CivitAI) 👑☁](ports-15.md#node-147) | `Bjornulf_APIGenerateCivitAIAddLORA` | 2 / 1 | `add_LORA` |
| [📥🕑🤖 Load CivitAI Links](ports-15.md#node-148) | `Bjornulf_LoadCivitAILinks` | 4 / 1 | `IMAGE` · `STRING` |

<a name="group-5"></a>

### Custom

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [📌🅰️ Set Variable from Text](ports-15.md#node-149) | `Bjornulf_TextToVariable` | 2 / 0 | `STRING` |

<a name="group-6"></a>

### EasyUse/Image/LoadImage

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [📥🖼 Load Image Base64 (Transparency)](ports-15.md#node-150) | `Bjornulf_loadImageBase64Transparency` | 1 / 0 | `IMAGE` · `MASK` |

<a name="group-7"></a>

### FalAI

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [☁🎨 API Image Generator (FalAI) 🎨☁](ports-16.md#node-151) | `Bjornulf_APIGenerateFalAI` | 6 / 0 | `IMAGE` · `STRING` |

<a name="group-8"></a>

### OpenAI API

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [☁🎨 API Image Generator (openai, gpt-image-1)](ports-16.md#node-152) | `Bjornulf_APIGenerateGPT4o` | 3 / 5 | `IMAGE` |

<a name="group-9"></a>

### Utilities/Math

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🧮 Basic Math](ports-16.md#node-153) | `Bjornulf_MathNode` | 2 / 0 | `FLOAT` · `INT` · `STRING` |

<a name="group-10"></a>

### audio

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔊▶ Audio Preview (Audio player)](ports-16.md#node-154) | `Bjornulf_AudioPreview` | 3 / 0 | Output node |
| [🔊▶ Play Audio](ports-16.md#node-155) | `Bjornulf_PlayAudio` | 1 / 2 | `*` |

<a name="group-11"></a>

### image

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔪🖼 Horizontal Cut and Shift 🔼🔽](ports-16.md#node-156) | `Bjornulf_HorizontalCutAndShift` | 5 / 0 | `IMAGE` |
| [🖼👁 Preview (first) image](ports-16.md#node-157) | `Bjornulf_PreviewFirstImage` | 0 / 2 | Output node |
| [🖼📹🔨 Reassemble Image/Video Grid](ports-16.md#node-158) | `Bjornulf_ReassembleImageGrid` | 3 / 13 | `IMAGE` |
| [🖼📹🔪 Split Image/Video Grid](ports-16.md#node-159) | `Bjornulf_SplitImageGrid` | 4 / 0 | `IMAGE` · `INT` |

<a name="group-12"></a>

### image/upscaling

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🖼 Upscale Image with Transparency (with model)](ports-16.md#node-160) | `Bjornulf_ImageUpscaleWithModelTransparency` | 2 / 0 | `IMAGE` |

<a name="group-13"></a>

### ollama

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🦙 Ollama Configuration ⚙](ports-17.md#node-161) | `Bjornulf_OllamaConfig` | 2 / 0 | `OLLAMA_CONFIG` |

<a name="group-14"></a>

### text

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔛📝 Match 10 Text to Input](ports-17.md#node-162) | `Bjornulf_MatchTextToInput` | 1 / 21 | `*` |
