<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="Bjornulf Custom Nodes · 逐边调整蒙版的扩展与柔化范围"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/137-numbered-lines.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

把提示词处理、LoRA 选择、蒙版和音视频工具放进同一套工作流。例如，先整理角色描述，再选择对应的 LoRA，最后用音视频同步节点检查成片。调用外部生成服务时需要配置对应接口。

## 使用示例

![接入目标蒙版 → 扩展矩形边界 → 分别柔化四条边 → 输出过渡蒙版](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.1.13**　·　**162** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install bjornulf-custom-nodes-offline@1.1.13 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **☁🎨 API Image Generator (Black Forest Labs - Flux) 🎨☁**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [☁🎨 API Image Generator (Black Forest Labs - Flux) 🎨☁](docs-cn/ports-01.md#node-1) | `Bjornulf_APIGenerateFlux` | 7 / 7 | `IMAGE` |
| [⏸️ Paused. Resume or Stop, Pick 👇](docs-cn/ports-01.md#node-2) | `Bjornulf_PauseResume` | 2 / 0 | `*` |
| [⏸️ Paused. Select input, Pick 👇](docs-cn/ports-01.md#node-3) | `Bjornulf_PickInput` | 2 / 0 | `*` |
| [▢➜⬛ Remove image Transparency (alpha)](docs-cn/ports-01.md#node-4) | `Bjornulf_RemoveTransparency` | 3 / 0 | `IMAGE` |
| [☁🎨 API Image Generator (Stability - Stable Diffusion) 🎨☁](docs-cn/ports-01.md#node-5) | `Bjornulf_APIGenerateStability` | 2 / 5 | `IMAGE` |
| [♻ Loop](docs-cn/ports-01.md#node-6) | `Bjornulf_LoopBasicBatch` | 2 / 1 | `*` |
| [♻ Loop (All Lines from input 🔗 combine by lines)](docs-cn/ports-01.md#node-7) | `Bjornulf_CombineTextsByLines` | 2 / 0 | `STRING` |
| [♻ Loop (All Lines from input)](docs-cn/ports-01.md#node-8) | `Bjornulf_LoopAllLines` | 1 / 0 | `STRING` |
| [♻ Loop (All Samplers)](docs-cn/ports-01.md#node-9) | `Bjornulf_LoopSamplers` | 1 / 0 | `COMBO` |
| [♻ Loop (All Schedulers)](docs-cn/ports-01.md#node-10) | `Bjornulf_LoopSchedulers` | 1 / 0 | `COMBO` |
| [♻ Loop (Float)](docs-cn/ports-02.md#node-11) | `Bjornulf_LoopFloat` | 3 / 0 | `FLOAT` |
| [♻ Loop (Integer)](docs-cn/ports-02.md#node-12) | `Bjornulf_LoopInteger` | 3 / 0 | `INT` |
| [♻ Loop (Model+Clip+Vae)](docs-cn/ports-02.md#node-13) | `Bjornulf_LoopModelClipVae` | 7 / 0 | `MODEL` · `CLIP` · `VAE` |
| [♻ Loop (My combos Sampler⚔Scheduler)](docs-cn/ports-02.md#node-14) | `Bjornulf_LoopCombosSamplersSchedulers` | 1 / 0 | `COMBO` |
| [♻ Loop (Texts)](docs-cn/ports-02.md#node-15) | `Bjornulf_LoopTexts` | 1 / 0 | `STRING` |
| [♻ Loop (✒🗔🅰️ Advanced Write Text)](docs-cn/ports-02.md#node-16) | `Bjornulf_LoopWriteText` | 1 / 1 | `STRING` |
| [♻ Loop Load checkpoint (Model Selector)](docs-cn/ports-02.md#node-17) | `Bjornulf_LoopModelSelector` | 1 / 10 | `MODEL` · `CLIP` · `VAE` … |
| [♻🌄📝 List Looper (Text Generator Scenes)](docs-cn/ports-02.md#node-18) | `Bjornulf_ListLooperScene` | 6 / 0 | `*` |
| [♻🎨📝 List Looper (Text Generator Styles)](docs-cn/ports-02.md#node-19) | `Bjornulf_ListLooperStyle` | 6 / 0 | `*` |
| [♻🎲 Loop Random Seed](docs-cn/ports-02.md#node-20) | `Bjornulf_LoopRandomSeed` | 2 / 0 | `INT` |
| [♻👑 Loop Lora Selector](docs-cn/ports-03.md#node-21) | `Bjornulf_LoopLoraSelector` | 3 / 60 | `MODEL` · `CLIP` · `STRING` |
| [♻👗 List Looper (Text Generator Outfits Female)](docs-cn/ports-03.md#node-22) | `Bjornulf_ListLooperOutfitFemale` | 18 / 0 | `*` |
| [♻👚 List Looper (Text Generator Outfits Male)](docs-cn/ports-03.md#node-23) | `Bjornulf_ListLooperOutfitMale` | 16 / 0 | `*` |
| [♻👨‍🦰👩‍🦰👾 List Looper (Text Generator Characters)](docs-cn/ports-03.md#node-24) | `Bjornulf_ListLooperCharacter` | 23 / 0 | `*` |
| [♻📑 Loop Sequential (input Lines)](docs-cn/ports-03.md#node-25) | `Bjornulf_LoopLinesSequential` | 2 / 0 | `STRING` · `INT` |
| [♻📑 Loop Sequential (Integer)](docs-cn/ports-03.md#node-26) | `Bjornulf_LoopIntegerSequential` | 3 / 0 | `INT` |
| [♻🔥📝 List Looper (Text Generator)](docs-cn/ports-03.md#node-27) | `Bjornulf_ListLooper` | 4 / 0 | `*` |
| [♻🖼 Loop (Images)](docs-cn/ports-03.md#node-28) | `Bjornulf_LoopImages` | 1 / 0 | `IMAGE` |
| [⚙📹 FFmpeg Configuration 📹⚙](docs-cn/ports-03.md#node-29) | `Bjornulf_FFmpegConfig` | 17 / 0 | `STRING` |
| [✒ Write Text](docs-cn/ports-03.md#node-30) | `Bjornulf_WriteText` | 1 / 0 | `STRING` |
| [✒👉 Write Pick Me Chain](docs-cn/ports-04.md#node-31) | `Bjornulf_WriteTextPickMeChain` | 2 / 1 | `STRING` |
| [✒🗔🅰️ Advanced Write Text](docs-cn/ports-04.md#node-32) | `Bjornulf_WriteTextAdvanced` | 1 / 2 | `STRING` |
| [✨➜📝 Anything to Text](docs-cn/ports-04.md#node-33) | `Bjornulf_AnythingToText` | 1 / 0 | `STRING` |
| [✨➜🔢 Anything to Float](docs-cn/ports-04.md#node-34) | `Bjornulf_AnythingToFloat` | 1 / 0 | `FLOAT` |
| [✨➜🔢 Anything to Int](docs-cn/ports-04.md#node-35) | `Bjornulf_AnythingToInt` | 1 / 0 | `INT` |
| [🌄📝 Text Generator (Scene)](docs-cn/ports-04.md#node-36) | `Bjornulf_TextGeneratorScene` | 6 / 0 | `GEN_SCENE,STRING` |
| [🌎✒👉 Global Write Pick Me](docs-cn/ports-04.md#node-37) | `Bjornulf_WriteTextPickMeGlobal` | 3 / 0 | `STRING` |
| [🌎🎲 Global Seed Manager](docs-cn/ports-04.md#node-38) | `Bjornulf_GlobalSeedManager` | 1 / 0 | `INT` · `STRING` |
| [🌎📥 Load Global Pick Me](docs-cn/ports-04.md#node-39) | `Bjornulf_LoadTextPickMeGlobal` | 1 / 0 | `STRING` |
| [🎨📜 Style Selector (🎲 or ♻ or ♻📑) + Civitai urn](docs-cn/ports-04.md#node-40) | `Bjornulf_StyleSelector` | 8 / 0 | `STRING` |
| [🎨📝 Text Generator (Style)](docs-cn/ports-05.md#node-41) | `Bjornulf_TextGeneratorStyle` | 8 / 0 | `GEN_STYLE,STRING` |
| [🎲 Random (Model+Clip+Vae)](docs-cn/ports-05.md#node-42) | `Bjornulf_RandomModelClipVae` | 8 / 0 | `MODEL` · `CLIP` · `VAE` |
| [🎲 Random (Texts)](docs-cn/ports-05.md#node-43) | `Bjornulf_RandomTexts` | 3 / 0 | `STRING` |
| [🎲 Random Float](docs-cn/ports-05.md#node-44) | `Bjornulf_RandomFloatNode` | 3 / 0 | `FLOAT` · `STRING` |
| [🎲 Random Integer](docs-cn/ports-05.md#node-45) | `Bjornulf_RandomIntNode` | 3 / 0 | `INT` · `STRING` |
| [🎲 Random line from input](docs-cn/ports-05.md#node-46) | `Bjornulf_RandomLineFromInput` | 2 / 0 | `STRING` |
| [🎲 Random Load checkpoint (Model Selector)](docs-cn/ports-05.md#node-47) | `Bjornulf_RandomModelSelector` | 1 / 11 | `MODEL` · `CLIP` · `VAE` … |
| [🎲👑 Random Lora Selector](docs-cn/ports-05.md#node-48) | `Bjornulf_RandomLoraSelector` | 5 / 11 | `MODEL` · `CLIP` · `STRING` |
| [🎲🖼 Random Image](docs-cn/ports-05.md#node-49) | `Bjornulf_RandomImage` | 1 / 0 | `IMAGE` |
| [👁 Show (Float)](docs-cn/ports-05.md#node-50) | `Bjornulf_ShowFloat` | 1 / 0 | 执行终点 |
| [👁 Show (Int)](docs-cn/ports-06.md#node-51) | `Bjornulf_ShowInt` | 1 / 0 | 执行终点 |
| [👁 Show (JSON)](docs-cn/ports-06.md#node-52) | `Bjornulf_ShowJson` | 1 / 0 | 执行终点 |
| [👁 Show (String/Text)](docs-cn/ports-06.md#node-53) | `Bjornulf_ShowStringText` | 1 / 0 | 执行终点 |
| [👁 Show (Text, Int, Float)](docs-cn/ports-06.md#node-54) | `Bjornulf_ShowText` | 1 / 0 | 执行终点 |
| [👑 Combine Loras, Lora stack](docs-cn/ports-06.md#node-55) | `Bjornulf_AllLoraSelector` | 3 / 60 | `MODEL` · `CLIP` · `STRING` |
| [👗 Text Generator (Outfit Female)](docs-cn/ports-06.md#node-56) | `Bjornulf_TextGeneratorOutfitFemale` | 28 / 0 | `GEN_OUTFIT,STRING` |
| [👚 Text Generator (Outfit Male)](docs-cn/ports-06.md#node-57) | `Bjornulf_TextGeneratorOutfitMale` | 24 / 0 | `GEN_OUTFIT,STRING` |
| [👨‍🦰📝 Text Generator (Character Male)](docs-cn/ports-06.md#node-58) | `Bjornulf_TextGeneratorCharacterMale` | 16 / 3 | `GEN_CHARACTER,STRING` |
| [👩‍🦰📝 Text Generator (Character Female)](docs-cn/ports-06.md#node-59) | `Bjornulf_TextGeneratorCharacterFemale` | 17 / 3 | `GEN_CHARACTER,STRING` |
| [👺➜▢ Convert mask to rectangle](docs-cn/ports-06.md#node-60) | `Bjornulf_BoundingRectangleMask` | 5 / 0 | `MASK` |
| [👺➜▢ Convert mask to rectangle (with Blur)](docs-cn/ports-07.md#node-61) | `Bjornulf_BoundingRectangleMaskBlur` | 10 / 0 | `MASK` |
| [👺🔪 Largest Mask Only](docs-cn/ports-07.md#node-62) | `Bjornulf_LargestMaskOnly` | 2 / 0 | `MASK` |
| [👾📝 Text Generator (Character Creature)](docs-cn/ports-07.md#node-63) | `Bjornulf_TextGeneratorCharacterCreature` | 14 / 1 | `GEN_CHARACTER,STRING` |
| [💃🕺📝 Text Generator (Character Pose)](docs-cn/ports-07.md#node-64) | `Bjornulf_TextGeneratorCharacterPose` | 14 / 2 | `GEN_POSE,STRING` |
| [💾 Huggingface Downloader](docs-cn/ports-07.md#node-65) | `Bjornulf_HuggingFaceDownloader` | 4 / 1 | `STRING` |
| [💾 Save Text](docs-cn/ports-07.md#node-66) | `Bjornulf_SaveText` | 2 / 0 | `STRING` |
| [💾🅰️ Save Global Variables](docs-cn/ports-07.md#node-67) | `Bjornulf_SaveGlobalVariables` | 2 / 1 | `STRING` |
| [💾📹 Save Video (tmp\_api.mp4/mkv/webm) ⚠️💣](docs-cn/ports-07.md#node-68) | `Bjornulf_SaveTmpVideo` | 1 / 0 | 执行终点 |
| [💾🔊 Save Audio (tmp\_api.wav/mp3) ⚠️💣](docs-cn/ports-07.md#node-69) | `Bjornulf_SaveTmpAudio` | 0 / 2 | 执行终点 |
| [💾🖼 Save Image (exact path, exact name) ⚠️💣](docs-cn/ports-07.md#node-70) | `Bjornulf_SaveImagePath` | 2 / 0 | 执行终点 |
| [💾🖼 Save Image (tmp\_api.png) ⚠️💣](docs-cn/ports-08.md#node-71) | `Bjornulf_SaveTmpImage` | 1 / 0 | 执行终点 |
| [💾🖼📁 Save Image(s) to a folder](docs-cn/ports-08.md#node-72) | `Bjornulf_SaveImageToFolder` | 2 / 0 | `IMAGE` |
| [📊🔍 Text Analyzer](docs-cn/ports-08.md#node-73) | `Bjornulf_TextAnalyzer` | 1 / 0 | `INT` · `STRING` · `FLOAT` |
| [📏 Resize Image](docs-cn/ports-08.md#node-74) | `Bjornulf_ResizeImage` | 3 / 0 | `IMAGE` |
| [📏 Resize Image Percentage](docs-cn/ports-08.md#node-75) | `Bjornulf_ResizeImagePercentage` | 2 / 0 | `IMAGE` · `INT` |
| [📑👈 Select from List](docs-cn/ports-08.md#node-76) | `Bjornulf_ListSelector` | 3 / 0 | `INT` · `STRING` |
| [📒 Note](docs-cn/ports-08.md#node-77) | `Bjornulf_DisplayNote` | 2 / 0 | `*` |
| [📝➜✨ Text to Anything](docs-cn/ports-08.md#node-78) | `Bjornulf_TextToAnything` | 1 / 0 | `*` |
| [📝➜📝 Replace text](docs-cn/ports-08.md#node-79) | `Bjornulf_TextReplace` | 8 / 0 | `STRING` |
| [📝➜🔊 TTS - Text to Speech](docs-cn/ports-08.md#node-80) | `Bjornulf_TextToSpeech` | 7 / 4 | `AUDIO` · `STRING` · `FLOAT` |
| [📝👈 Model-Clip-Vae selector (🎲 or ♻ or ♻📑)](docs-cn/ports-09.md#node-81) | `Bjornulf_ModelClipVaeSelector` | 13 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📝👈🅰️ Line selector (🎲 or ♻ or ♻📑)](docs-cn/ports-09.md#node-82) | `Bjornulf_LineSelector` | 7 / 1 | `STRING` · `INT` |
| [📝🔪 Text split in 10](docs-cn/ports-09.md#node-83) | `Bjornulf_TextSplitin10` | 3 / 0 | `STRING` |
| [📝🔪 Text split in 5](docs-cn/ports-09.md#node-84) | `Bjornulf_TextSplitin5` | 3 / 0 | `STRING` |
| [📥 Load checkpoint FLUX Dev (+Download from CivitAi)](docs-cn/ports-09.md#node-85) | `Bjornulf_CivitAIModelSelectorFLUX_D` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint FLUX Schnell (+Download from CivitAi)](docs-cn/ports-09.md#node-86) | `Bjornulf_CivitAIModelSelectorFLUX_S` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint Pony (+Download from CivitAi)](docs-cn/ports-09.md#node-87) | `Bjornulf_CivitAIModelSelectorPony` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint SD1.5 (+Download from CivitAi)](docs-cn/ports-09.md#node-88) | `Bjornulf_CivitAIModelSelectorSD15` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load checkpoint SDXL (+Download from CivitAi)](docs-cn/ports-09.md#node-89) | `Bjornulf_CivitAIModelSelectorSDXL` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [📥 Load Text From Bjornulf Folder](docs-cn/ports-09.md#node-90) | `Bjornulf_LoadTextFromFolder` | 1 / 0 | `STRING` |
| [📥 Load Text From Path](docs-cn/ports-10.md#node-91) | `Bjornulf_LoadTextFromPath` | 1 / 0 | `STRING` |
| [📥🅰️ Load Global Variables](docs-cn/ports-10.md#node-92) | `Bjornulf_LoadGlobalVariables` | 1 / 3 | `STRING` |
| [📥👑 Load Lora Pony (+Download from CivitAi)](docs-cn/ports-10.md#node-93) | `Bjornulf_CivitAILoraSelectorPONY` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥👑 Load Lora SD1.5 (+Download from CivitAi)](docs-cn/ports-10.md#node-94) | `Bjornulf_CivitAILoraSelectorSD15` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥👑 Load Lora SDXL (+Download from CivitAi)](docs-cn/ports-10.md#node-95) | `Bjornulf_CivitAILoraSelectorSDXL` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥👑 Load Lora with Path](docs-cn/ports-10.md#node-96) | `Bjornulf_LoaderLoraWithPath` | 4 / 1 | `MODEL` · `CLIP` · `STRING` |
| [📥👑📹 Load Lora Hunyuan Video (+Download from CivitAi)](docs-cn/ports-10.md#node-97) | `Bjornulf_CivitAILoraSelectorHunyuan` | 6 / 0 | `MODEL` · `CLIP` · `STRING` |
| [📥🖼 Load Image with Transparency From Path](docs-cn/ports-10.md#node-98) | `Bjornulf_LoadImageWithTransparencyFromPath` | 1 / 0 | `IMAGE` · `MASK` · `STRING` |
| [📥🖼 Load Image with Transparency ▢](docs-cn/ports-10.md#node-99) | `Bjornulf_LoadImageWithTransparency` | 1 / 0 | `IMAGE` · `MASK` · `STRING` |
| [📥🖼📂 Load Images from output folder](docs-cn/ports-10.md#node-100) | `Bjornulf_LoadImagesFromSelectedFolder` | 1 / 0 | `IMAGE` |
| [📥🖼📒 Image Note (Load image)](docs-cn/ports-11.md#node-101) | `Bjornulf_ImageNoteLoadImage` | 4 / 0 | `IMAGE` · `MASK` · `STRING` |
| [📹 video PingPong](docs-cn/ports-11.md#node-102) | `Bjornulf_VideoPingPong` | 0 / 3 | `IMAGE` |
| [📹➜📹 Convert Video (FFmpeg)](docs-cn/ports-11.md#node-103) | `Bjornulf_ConvertVideo` | 3 / 1 | `STRING` |
| [📹➜🖼 Video Path to Images (Load video)](docs-cn/ports-11.md#node-104) | `Bjornulf_VideoToImagesList` | 3 / 0 | `IMAGE` · `FLOAT` · `INT` |
| [📹👁 Video Preview](docs-cn/ports-11.md#node-105) | `Bjornulf_VideoPreview` | 4 / 2 | 执行终点 |
| [📹🔊 Combine Video + Audio](docs-cn/ports-11.md#node-106) | `Bjornulf_CombineVideoAudio` | 0 / 5 | `STRING` · `FLOAT` · `INT` |
| [📹🔍 Video details (FFmpeg) ⚙](docs-cn/ports-11.md#node-107) | `Bjornulf_VideoDetails` | 3 / 0 | `STRING` · `INT` · `FLOAT` |
| [📹🔗 Concat Videos (FFmpeg)](docs-cn/ports-11.md#node-108) | `Bjornulf_ConcatVideos` | 3 / 1 | `STRING` |
| [📹🔗 Concat Videos from list (FFmpeg)](docs-cn/ports-11.md#node-109) | `Bjornulf_ConcatVideosFromList` | 3 / 1 | `STRING` |
| [🔀 If-Else (input / compare\_with)](docs-cn/ports-11.md#node-110) | `Bjornulf_IfElse` | 4 / 1 | `*` · `STRING` |
| [🔀🎲 Text scrambler (🧑 Character)](docs-cn/ports-12.md#node-111) | `Bjornulf_ScramblerCharacter` | 2 / 13 | `STRING` |
| [🔊 TTS Configuration ⚙](docs-cn/ports-12.md#node-112) | `Bjornulf_XTTSConfig` | 3 / 0 | `TTS_URL` · `TTS_LANGUAGE` · `TTS_SPEAKER` |
| [🔊➜📝 STT - Speech to Text](docs-cn/ports-12.md#node-113) | `Bjornulf_SpeechToText` | 1 / 3 | `STRING` |
| [🔊📹 Audio Video Sync](docs-cn/ports-12.md#node-114) | `Bjornulf_AudioVideoSync` | 2 / 6 | `IMAGE` · `AUDIO` · `STRING` … |
| [🔗 Combine (Texts)](docs-cn/ports-12.md#node-115) | `Bjornulf_CombineTexts` | 2 / 0 | `STRING` |
| [🔛✨ Anything Switch On/Off](docs-cn/ports-12.md#node-116) | `Bjornulf_SwitchAnything` | 2 / 0 | `*` |
| [🔛📝 Text Switch On/Off](docs-cn/ports-12.md#node-117) | `Bjornulf_SwitchText` | 3 / 0 | `STRING` |
| [🔢 Add line numbers](docs-cn/ports-12.md#node-118) | `Bjornulf_AddLineNumbers` | 1 / 0 | `STRING` |
| [🔢🎲 Text with random Seed](docs-cn/ports-12.md#node-119) | `Bjornulf_TextToStringAndSeed` | 2 / 0 | `STRING` · `INT` |
| [🔥📝 Image Text Generator 📝🔥](docs-cn/ports-12.md#node-120) | `Bjornulf_TextGenerator` | 6 / 3 | `STRING` |
| [🔧👨‍🔧📝 Text Generator (Object for Character)](docs-cn/ports-13.md#node-121) | `Bjornulf_TextGeneratorCharacterObject` | 4 / 1 | `GEN_OBJECT,STRING` |
| [🔮 OpenAI Vision Node](docs-cn/ports-13.md#node-122) | `Bjornulf_OpenAIVisionNode` | 4 / 0 | `STRING` |
| [🖼+🖼 Stack two images (Background+Overlay alpha)](docs-cn/ports-13.md#node-123) | `Bjornulf_CombineBackgroundOverlay` | 4 / 1 | `IMAGE` · `MASK` |
| [🖼✂ Cut Image with Mask](docs-cn/ports-13.md#node-124) | `Bjornulf_ImageMaskCutter` | 2 / 0 | `IMAGE` |
| [🖼➜📹 images to video (FFMPEG Save Video)](docs-cn/ports-13.md#node-125) | `Bjornulf_imagesToVideo` | 4 / 3 | `STRING` |
| [🖼➜📹 Images to Video path (tmp video) (FFmpeg)](docs-cn/ports-13.md#node-126) | `Bjornulf_ImagesListToVideo` | 2 / 3 | `STRING` |
| [🖼➜🔲 Image to grayscale (black &amp; white)](docs-cn/ports-13.md#node-127) | `Bjornulf_GrayscaleTransform` | 2 / 0 | `IMAGE` |
| [🖼👁 Preview 1-4 images (compare)](docs-cn/ports-13.md#node-128) | `Bjornulf_FourImageViewer` | 0 / 4 | `IMAGE` |
| [🖼👈 Select an Image, Pick](docs-cn/ports-13.md#node-129) | `Bjornulf_SelectImageFromList` | 2 / 0 | `IMAGE` |
| [🖼💬 Save image for Bjornulf LobeChat](docs-cn/ports-13.md#node-130) | `Bjornulf_SaveBjornulfLobeChat` | 1 / 0 | 执行终点 |
| [🖼📒 Image Note](docs-cn/ports-14.md#node-131) | `Bjornulf_ImageNote` | 0 / 5 | `STRING` |
| [🖼🔍 Image Details](docs-cn/ports-14.md#node-132) | `Bjornulf_ImageDetails` | 1 / 0 | `INT` · `BOOL` · `STRING` |
| [🖼🔗 Combine Images](docs-cn/ports-14.md#node-133) | `Bjornulf_CombineImages` | 3 / 0 | `IMAGE` |
| [🖼🖼 Merge Images/Videos 📹📹 (Horizontally)](docs-cn/ports-14.md#node-134) | `Bjornulf_MergeImagesHorizontally` | 2 / 2 | `IMAGE` |
| [🖼🖼 Merge Images/Videos 📹📹 (Vertically)](docs-cn/ports-14.md#node-135) | `Bjornulf_MergeImagesVertically` | 2 / 2 | `IMAGE` |
| [🟩➜▢ Green Screen to Transparency](docs-cn/ports-14.md#node-136) | `Bjornulf_GreenScreenToTransparency` | 2 / 0 | `IMAGE` |
| [🦙 Ollama Job Selector 👇](docs-cn/ports-14.md#node-137) | `Bjornulf_OllamaSystemJobSelector` | 1 / 2 | `OLLAMA_JOB` · `STRING` |
| [🦙 Ollama Persona Selector 👇](docs-cn/ports-14.md#node-138) | `Bjornulf_OllamaSystemPersonaSelector` | 1 / 1 | `OLLAMA_PERSONA` · `STRING` |
| [🦙👁 Ollama Vision](docs-cn/ports-14.md#node-139) | `Bjornulf_OllamaImageVision` | 5 / 2 | `STRING` |
| [🦙👁 Ollama Vision Prompt Selector](docs-cn/ports-14.md#node-140) | `Bjornulf_OllamaVisionPromptSelector` | 1 / 2 | `STRING` |
| [🦙💬 Ollama Talk](docs-cn/ports-15.md#node-141) | `Bjornulf_OllamaTalk` | 7 / 3 | `STRING` |
| [🧑📝 Character Description Generator](docs-cn/ports-15.md#node-142) | `Bjornulf_CharacterDescriptionGenerator` | 1 / 0 | `STRING` |
| [🧹 Free VRAM hack](docs-cn/ports-15.md#node-143) | `Bjornulf_FreeVRAM` | 1 / 0 | `*` |
| [🩷 Empty Latent Selector](docs-cn/ports-15.md#node-144) | `Bjornulf_LatentResolutionSelector` | 2 / 0 | `LATENT` |
| [📝➜🔊 Kokoro - Text to Speech](docs-cn/ports-15.md#node-145) | `Bjornulf_KokoroTTS` | 8 / 1 | `AUDIO` · `STRING` · `FLOAT` |
| [☁🎨 API Image Generator (CivitAI) 🎨☁](docs-cn/ports-15.md#node-146) | `Bjornulf_APIGenerateCivitAI` | 10 / 5 | `IMAGE` · `STRING` |
| [☁👑 Add Lora (API ONLY - CivitAI) 👑☁](docs-cn/ports-15.md#node-147) | `Bjornulf_APIGenerateCivitAIAddLORA` | 2 / 1 | `add_LORA` |
| [📥🕑🤖 Load CivitAI Links](docs-cn/ports-15.md#node-148) | `Bjornulf_LoadCivitAILinks` | 4 / 1 | `IMAGE` · `STRING` |
| [📌🅰️ Set Variable from Text](docs-cn/ports-15.md#node-149) | `Bjornulf_TextToVariable` | 2 / 0 | `STRING` |
| [📥🖼 Load Image Base64 (Transparency)](docs-cn/ports-15.md#node-150) | `Bjornulf_loadImageBase64Transparency` | 1 / 0 | `IMAGE` · `MASK` |
| [☁🎨 API Image Generator (FalAI) 🎨☁](docs-cn/ports-16.md#node-151) | `Bjornulf_APIGenerateFalAI` | 6 / 0 | `IMAGE` · `STRING` |
| [☁🎨 API Image Generator (openai, gpt-image-1)](docs-cn/ports-16.md#node-152) | `Bjornulf_APIGenerateGPT4o` | 3 / 5 | `IMAGE` |
| [🧮 Basic Math](docs-cn/ports-16.md#node-153) | `Bjornulf_MathNode` | 2 / 0 | `FLOAT` · `INT` · `STRING` |
| [🔊▶ Audio Preview (Audio player)](docs-cn/ports-16.md#node-154) | `Bjornulf_AudioPreview` | 3 / 0 | 执行终点 |
| [🔊▶ Play Audio](docs-cn/ports-16.md#node-155) | `Bjornulf_PlayAudio` | 1 / 2 | `*` |
| [🔪🖼 Horizontal Cut and Shift 🔼🔽](docs-cn/ports-16.md#node-156) | `Bjornulf_HorizontalCutAndShift` | 5 / 0 | `IMAGE` |
| [🖼👁 Preview (first) image](docs-cn/ports-16.md#node-157) | `Bjornulf_PreviewFirstImage` | 0 / 2 | 执行终点 |
| [🖼📹🔨 Reassemble Image/Video Grid](docs-cn/ports-16.md#node-158) | `Bjornulf_ReassembleImageGrid` | 3 / 13 | `IMAGE` |
| [🖼📹🔪 Split Image/Video Grid](docs-cn/ports-16.md#node-159) | `Bjornulf_SplitImageGrid` | 4 / 0 | `IMAGE` · `INT` |
| [🖼 Upscale Image with Transparency (with model)](docs-cn/ports-16.md#node-160) | `Bjornulf_ImageUpscaleWithModelTransparency` | 2 / 0 | `IMAGE` |
| [🦙 Ollama Configuration ⚙](docs-cn/ports-17.md#node-161) | `Bjornulf_OllamaConfig` | 2 / 0 | `OLLAMA_CONFIG` |
| [🔛📝 Match 10 Text to Input](docs-cn/ports-17.md#node-162) | `Bjornulf_MatchTextToInput` | 1 / 21 | `*` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# bjornulf-custom-nodes-offline

Offline-ready, memory-guarded repackaging of [Bjornulf_custom_nodes](https://github.com/justUmen/Bjornulf_custom_nodes) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`38` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `2` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `4` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
