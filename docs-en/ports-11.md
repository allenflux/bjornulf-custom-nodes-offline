# Bjornulf Custom Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [📥🖼📒 Image Note (Load image)](#node-101) | `Bjornulf_ImageNoteLoadImage` | 4 / 0 | `IMAGE` · `MASK` · `STRING` |
| [📹 video PingPong](#node-102) | `Bjornulf_VideoPingPong` | 0 / 3 | `IMAGE` |
| [📹➜📹 Convert Video (FFmpeg)](#node-103) | `Bjornulf_ConvertVideo` | 3 / 1 | `STRING` |
| [📹➜🖼 Video Path to Images (Load video)](#node-104) | `Bjornulf_VideoToImagesList` | 3 / 0 | `IMAGE` · `FLOAT` · `INT` |
| [📹👁 Video Preview](#node-105) | `Bjornulf_VideoPreview` | 4 / 2 | Output node |
| [📹🔊 Combine Video + Audio](#node-106) | `Bjornulf_CombineVideoAudio` | 0 / 5 | `STRING` · `FLOAT` · `INT` |
| [📹🔍 Video details (FFmpeg) ⚙](#node-107) | `Bjornulf_VideoDetails` | 3 / 0 | `STRING` · `INT` · `FLOAT` |
| [📹🔗 Concat Videos (FFmpeg)](#node-108) | `Bjornulf_ConcatVideos` | 3 / 1 | `STRING` |
| [📹🔗 Concat Videos from list (FFmpeg)](#node-109) | `Bjornulf_ConcatVideosFromList` | 3 / 1 | `STRING` |
| [🔀 If-Else (input / compare\_with)](#node-110) | `Bjornulf_IfElse` | 4 / 1 | `*` · `STRING` |

<a name="node-101"></a>

### 📥🖼📒 Image Note (Load image)

Workflow ID `Bjornulf_ImageNoteLoadImage` · Menu `Bjornulf`

![📥🖼📒 Image Note (Load image) · wiring diagram](../docs-cn/art/node-101.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Required | `note` | `STRING` | Text |
| Required | `note_2` | `STRING` | Text |
| Required | `note_3` | `STRING` | Text |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `image_path` | `STRING` | Text |
| Output 4 | `note` | `STRING` | Text |

<a name="node-102"></a>

### 📹 video PingPong

Workflow ID `Bjornulf_VideoPingPong` · Menu `Bjornulf`

![📹 video PingPong · wiring diagram](../docs-cn/art/node-102.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `images` | `IMAGE` | Image batch |
| Optional | `video_path` | `STRING` | Text |
| Optional | `use_python_ffmpeg` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGES` | `IMAGE` | Image batch |

<a name="node-103"></a>

### 📹➜📹 Convert Video (FFmpeg)

Workflow ID `Bjornulf_ConvertVideo` · Menu `Bjornulf`

![📹➜📹 Convert Video (FFmpeg) · wiring diagram](../docs-cn/art/node-103.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video_path` | `STRING` | Connected input |
| Required | `output_filename` | `STRING` | Text |
| Required | `use_python_ffmpeg` | `BOOLEAN` | Boolean |
| Optional | `FFMPEG_CONFIG_JSON` | `STRING` | Connected input |
| Output 1 | `video_path` | `STRING` | Text |
| Output 2 | `ffmpeg_command` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-104"></a>

### 📹➜🖼 Video Path to Images (Load video)

Workflow ID `Bjornulf_VideoToImagesList` · Menu `Bjornulf`

![📹➜🖼 Video Path to Images (Load video) · wiring diagram](../docs-cn/art/node-104.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video_path` | `STRING` | Connected input |
| Required | `frame_interval` | `INT` | 1 to 100 |
| Required | `max_frames` | `INT` | 0 to 10000 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `initial_fps` | `FLOAT` | Float |
| Output 3 | `new_fps` | `FLOAT` | Float |
| Output 4 | `total_frames` | `INT` | Integer |

<a name="node-105"></a>

### 📹👁 Video Preview

Workflow ID `Bjornulf_VideoPreview` · Menu `Bjornulf`

![📹👁 Video Preview · wiring diagram](../docs-cn/art/node-105.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `fps_for_IMAGES` | `FLOAT` | 1.0 to 60.0 |
| Required | `autoplay` | `BOOLEAN` | Boolean |
| Required | `mute` | `BOOLEAN` | Boolean |
| Required | `loop` | `BOOLEAN` | Boolean |
| Optional | `video_path` | `STRING` | Connected input |
| Optional | `IMAGES` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-106"></a>

### 📹🔊 Combine Video + Audio

Workflow ID `Bjornulf_CombineVideoAudio` · Menu `Bjornulf`

![📹🔊 Combine Video + Audio · wiring diagram](../docs-cn/art/node-106.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `IMAGES` | `IMAGE` | Connected input |
| Optional | `AUDIO` | `AUDIO` | Connected input |
| Optional | `audio_path` | `STRING` | Connected input |
| Optional | `video_path` | `STRING` | Connected input |
| Optional | `fps` | `FLOAT` | 1.0 to 120.0 |
| Output 1 | `video_path` | `STRING` | Text |
| Output 2 | `video_duration` | `FLOAT` | Float |
| Output 3 | `fps` | `FLOAT` | Float |
| Output 4 | `number_of_frames` | `INT` | Integer |

<a name="node-107"></a>

### 📹🔍 Video details (FFmpeg) ⚙

Workflow ID `Bjornulf_VideoDetails` · Menu `Bjornulf`

![📹🔍 Video details (FFmpeg) ⚙ · wiring diagram](../docs-cn/art/node-107.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video_path` | `STRING` | Connected input |
| Required | `ffprobe_path` | `STRING` | Text |
| Required | `use_python_ffmpeg` | `BOOLEAN` | Boolean |
| Output 1 | `filename` | `STRING` | Text |
| Output 2 | `video_path` | `STRING` | Text |
| Output 3 | `width` | `INT` | Integer |
| Output 4 | `height` | `INT` | Integer |
| Output 5 | `fps` | `FLOAT` | Float |
| Output 6 | `total_frames` | `INT` | Integer |
| Output 7 | `duration_seconds` | `INT` | Integer |
| Output 8 | `video_codec` | `STRING` | Text |
| Output 9 | `video_bitrate` | `STRING` | Text |
| Output 10 | `pixel_format` | `STRING` | Text |
| Output 11 | `audio_codec` | `STRING` | Text |
| Output 12 | `audio_bitrate` | `STRING` | Text |
| Output 13 | `container_format` | `STRING` | Text |
| Output 14 | `duration_seconds_float` | `FLOAT` | Float |
| Output 15 | `full_info` | `STRING` | Text |
| Output 16 | `FFMPEG_CONFIG_JSON` | `STRING` | Text |

<a name="node-108"></a>

### 📹🔗 Concat Videos (FFmpeg)

Workflow ID `Bjornulf_ConcatVideos` · Menu `Bjornulf`

![📹🔗 Concat Videos (FFmpeg) · wiring diagram](../docs-cn/art/node-108.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_of_videos` | `INT` | 2 to 50 |
| Required | `output_filename` | `STRING` | Text |
| Required | `use_python_ffmpeg` | `BOOLEAN` | Boolean |
| Optional | `FFMPEG_CONFIG_JSON` | `STRING` | Connected input |
| Output 1 | `concat_path` | `STRING` | Text |
| Output 2 | `ffmpeg_command` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-109"></a>

### 📹🔗 Concat Videos from list (FFmpeg)

Workflow ID `Bjornulf_ConcatVideosFromList` · Menu `Bjornulf`

![📹🔗 Concat Videos from list (FFmpeg) · wiring diagram](../docs-cn/art/node-109.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `files` | `STRING` | Connected input |
| Required | `output_filename` | `STRING` | Text |
| Required | `use_python_ffmpeg` | `BOOLEAN` | Boolean |
| Optional | `FFMPEG_CONFIG_JSON` | `STRING` | Connected input |
| Output 1 | `concat_path` | `STRING` | Text |
| Output 2 | `ffmpeg_command` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-110"></a>

### 🔀 If-Else (input / compare\_with)

Workflow ID `Bjornulf_IfElse` · Menu `Bjornulf`

![🔀 If-Else (input / compare_with) · wiring diagram](../docs-cn/art/node-110.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input` | `*` | Connected input |
| Required | `input_type` | `COMBO` | Dropdown |
| Required | `send_if_true` | `*` | Wildcard |
| Required | `compare_with` | `STRING` | Text |
| Optional | `send_if_false` | `*` | Wildcard |
| Output 1 | `output` | `*` | Wildcard |
| Output 2 | `rejected` | `*` | Wildcard |
| Output 3 | `input_type` | `STRING` | Text |
| Output 4 | `true_or_false` | `STRING` | Text |
| Output 5 | `details` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)
