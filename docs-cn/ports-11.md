# Bjornulf\_custom\_nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [📥🖼📒 Image Note (Load image)](#node-101) | `Bjornulf_ImageNoteLoadImage` | 4 / 0 | `IMAGE` · `MASK` · `STRING` |
| [📹 video PingPong](#node-102) | `Bjornulf_VideoPingPong` | 0 / 3 | `IMAGE` |
| [📹➜📹 Convert Video (FFmpeg)](#node-103) | `Bjornulf_ConvertVideo` | 3 / 1 | `STRING` |
| [📹➜🖼 Video Path to Images (Load video)](#node-104) | `Bjornulf_VideoToImagesList` | 3 / 0 | `IMAGE` · `FLOAT` · `INT` |
| [📹👁 Video Preview](#node-105) | `Bjornulf_VideoPreview` | 4 / 2 | 执行终点 |
| [📹🔊 Combine Video + Audio](#node-106) | `Bjornulf_CombineVideoAudio` | 0 / 5 | `STRING` · `FLOAT` · `INT` |
| [📹🔍 Video details (FFmpeg) ⚙](#node-107) | `Bjornulf_VideoDetails` | 3 / 0 | `STRING` · `INT` · `FLOAT` |
| [📹🔗 Concat Videos (FFmpeg)](#node-108) | `Bjornulf_ConcatVideos` | 3 / 1 | `STRING` |
| [📹🔗 Concat Videos from list (FFmpeg)](#node-109) | `Bjornulf_ConcatVideosFromList` | 3 / 1 | `STRING` |
| [🔀 If-Else (input / compare\_with)](#node-110) | `Bjornulf_IfElse` | 4 / 1 | `*` · `STRING` |

<a name="node-101"></a>

### 📥🖼📒 Image Note (Load image)

工作流标识 `Bjornulf_ImageNoteLoadImage`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Image Note (Load image)"]
    A["image · COMBO<br/>note · STRING<br/>note_2 · STRING<br/>note_3 · STRING"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>image_path · STRING<br/>note · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 必填 | `note` | `STRING` | 文本 |
| 必填 | `note_2` | `STRING` | 文本 |
| 必填 | `note_3` | `STRING` | 文本 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `image_path` | `STRING` | 文本 |
| 输出 4 | `note` | `STRING` | 文本 |

<a name="node-102"></a>

### 📹 video PingPong

工作流标识 `Bjornulf_VideoPingPong`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["video PingPong"]
    B["images · IMAGE<br/>video_path · STRING<br/>use_python_ffmpeg · BOOLEAN"] -->|可选| N
    N -->|输出| Z["IMAGES · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `images` | `IMAGE` | 图像批次 |
| 可选 | `video_path` | `STRING` | 文本 |
| 可选 | `use_python_ffmpeg` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGES` | `IMAGE` | 图像批次 |

<a name="node-103"></a>

### 📹➜📹 Convert Video (FFmpeg)

工作流标识 `Bjornulf_ConvertVideo`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Convert Video (FFmpeg)"]
    A["video_path · STRING<br/>output_filename · STRING<br/>use_python_ffmpeg · BOOLEAN"] -->|必填| N
    B["FFMPEG_CONFIG_JSON · STRING"] -->|可选| N
    N -->|输出| Z["video_path · STRING<br/>ffmpeg_command · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video_path` | `STRING` | 接线输入 |
| 必填 | `output_filename` | `STRING` | 文本 |
| 必填 | `use_python_ffmpeg` | `BOOLEAN` | 布尔值 |
| 可选 | `FFMPEG_CONFIG_JSON` | `STRING` | 接线输入 |
| 输出 1 | `video_path` | `STRING` | 文本 |
| 输出 2 | `ffmpeg_command` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-104"></a>

### 📹➜🖼 Video Path to Images (Load video)

工作流标识 `Bjornulf_VideoToImagesList`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Video Path to Images (Load video)"]
    A["video_path · STRING<br/>frame_interval · INT<br/>max_frames · INT"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>initial_fps · FLOAT<br/>new_fps · FLOAT<br/>total_frames · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video_path` | `STRING` | 接线输入 |
| 必填 | `frame_interval` | `INT` | 1 ～ 100 |
| 必填 | `max_frames` | `INT` | 0 ～ 10000 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `initial_fps` | `FLOAT` | 浮点数 |
| 输出 3 | `new_fps` | `FLOAT` | 浮点数 |
| 输出 4 | `total_frames` | `INT` | 整数 |

<a name="node-105"></a>

### 📹👁 Video Preview

工作流标识 `Bjornulf_VideoPreview`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Video Preview"]
    A["fps_for_IMAGES · FLOAT<br/>autoplay · BOOLEAN<br/>mute · BOOLEAN<br/>loop · BOOLEAN"] -->|必填| N
    B["video_path · STRING<br/>IMAGES · IMAGE"] -->|可选| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `fps_for_IMAGES` | `FLOAT` | 1.0 ～ 60.0 |
| 必填 | `autoplay` | `BOOLEAN` | 布尔值 |
| 必填 | `mute` | `BOOLEAN` | 布尔值 |
| 必填 | `loop` | `BOOLEAN` | 布尔值 |
| 可选 | `video_path` | `STRING` | 接线输入 |
| 可选 | `IMAGES` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-106"></a>

### 📹🔊 Combine Video + Audio

工作流标识 `Bjornulf_CombineVideoAudio`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Combine Video + Audio"]
    B["IMAGES · IMAGE<br/>AUDIO<br/>audio_path · STRING<br/>video_path · STRING<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["video_path · STRING<br/>video_duration · FLOAT<br/>fps · FLOAT<br/>number_of_frames · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `IMAGES` | `IMAGE` | 接线输入 |
| 可选 | `AUDIO` | `AUDIO` | 接线输入 |
| 可选 | `audio_path` | `STRING` | 接线输入 |
| 可选 | `video_path` | `STRING` | 接线输入 |
| 可选 | `fps` | `FLOAT` | 1.0 ～ 120.0 |
| 输出 1 | `video_path` | `STRING` | 文本 |
| 输出 2 | `video_duration` | `FLOAT` | 浮点数 |
| 输出 3 | `fps` | `FLOAT` | 浮点数 |
| 输出 4 | `number_of_frames` | `INT` | 整数 |

<a name="node-107"></a>

### 📹🔍 Video details (FFmpeg) ⚙

工作流标识 `Bjornulf_VideoDetails`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Video details (FFmpeg)"]
    A["video_path · STRING<br/>ffprobe_path · STRING<br/>use_python_ffmpeg · BOOLEAN"] -->|必填| N
    N -->|输出| Z["filename · STRING<br/>video_path · STRING<br/>width · INT<br/>height · INT<br/>另有 12 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video_path` | `STRING` | 接线输入 |
| 必填 | `ffprobe_path` | `STRING` | 文本 |
| 必填 | `use_python_ffmpeg` | `BOOLEAN` | 布尔值 |
| 输出 1 | `filename` | `STRING` | 文本 |
| 输出 2 | `video_path` | `STRING` | 文本 |
| 输出 3 | `width` | `INT` | 整数 |
| 输出 4 | `height` | `INT` | 整数 |
| 输出 5 | `fps` | `FLOAT` | 浮点数 |
| 输出 6 | `total_frames` | `INT` | 整数 |
| 输出 7 | `duration_seconds` | `INT` | 整数 |
| 输出 8 | `video_codec` | `STRING` | 文本 |
| 输出 9 | `video_bitrate` | `STRING` | 文本 |
| 输出 10 | `pixel_format` | `STRING` | 文本 |
| 输出 11 | `audio_codec` | `STRING` | 文本 |
| 输出 12 | `audio_bitrate` | `STRING` | 文本 |
| 输出 13 | `container_format` | `STRING` | 文本 |
| 输出 14 | `duration_seconds_float` | `FLOAT` | 浮点数 |
| 输出 15 | `full_info` | `STRING` | 文本 |
| 输出 16 | `FFMPEG_CONFIG_JSON` | `STRING` | 文本 |

<a name="node-108"></a>

### 📹🔗 Concat Videos (FFmpeg)

工作流标识 `Bjornulf_ConcatVideos`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Concat Videos (FFmpeg)"]
    A["number_of_videos · INT<br/>output_filename · STRING<br/>use_python_ffmpeg · BOOLEAN"] -->|必填| N
    B["FFMPEG_CONFIG_JSON · STRING"] -->|可选| N
    N -->|输出| Z["concat_path · STRING<br/>ffmpeg_command · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_of_videos` | `INT` | 2 ～ 50 |
| 必填 | `output_filename` | `STRING` | 文本 |
| 必填 | `use_python_ffmpeg` | `BOOLEAN` | 布尔值 |
| 可选 | `FFMPEG_CONFIG_JSON` | `STRING` | 接线输入 |
| 输出 1 | `concat_path` | `STRING` | 文本 |
| 输出 2 | `ffmpeg_command` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-109"></a>

### 📹🔗 Concat Videos from list (FFmpeg)

工作流标识 `Bjornulf_ConcatVideosFromList`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["Concat Videos from list (FFmpeg)"]
    A["files · STRING<br/>output_filename · STRING<br/>use_python_ffmpeg · BOOLEAN"] -->|必填| N
    B["FFMPEG_CONFIG_JSON · STRING"] -->|可选| N
    N -->|输出| Z["concat_path · STRING<br/>ffmpeg_command · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `files` | `STRING` | 接线输入 |
| 必填 | `output_filename` | `STRING` | 文本 |
| 必填 | `use_python_ffmpeg` | `BOOLEAN` | 布尔值 |
| 可选 | `FFMPEG_CONFIG_JSON` | `STRING` | 接线输入 |
| 输出 1 | `concat_path` | `STRING` | 文本 |
| 输出 2 | `ffmpeg_command` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-110"></a>

### 🔀 If-Else (input / compare\_with)

工作流标识 `Bjornulf_IfElse`　·　菜单 `Bjornulf`

```mermaid
flowchart LR
    N["If-Else (input / compare_with)"]
    A["input · *<br/>input_type · COMBO<br/>send_if_true · *<br/>compare_with · STRING"] -->|必填| N
    B["send_if_false · *"] -->|可选| N
    N -->|输出| Z["output · *<br/>rejected · *<br/>input_type · STRING<br/>true_or_false · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input` | `*` | 接线输入 |
| 必填 | `input_type` | `COMBO` | 下拉选项 |
| 必填 | `send_if_true` | `*` | 通配类型 |
| 必填 | `compare_with` | `STRING` | 文本 |
| 可选 | `send_if_false` | `*` | 通配类型 |
| 输出 1 | `output` | `*` | 通配类型 |
| 输出 2 | `rejected` | `*` | 通配类型 |
| 输出 3 | `input_type` | `STRING` | 文本 |
| 输出 4 | `true_or_false` | `STRING` | 文本 |
| 输出 5 | `details` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)
