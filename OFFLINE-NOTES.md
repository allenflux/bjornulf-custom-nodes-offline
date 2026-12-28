# Bjornulf 离线部署

安装时不执行 pip。按功能在服务端预置 cv2（opencv-python-headless）、ffmpeg-python、pydub、soundfile、torchaudio、fal-client 和 ollama。命令行媒体工具只接受系统 PATH 中的 ffmpeg 与 ffprobe。在线 API 仍需相应服务和授权，FAL_KEY、HF_TOKEN 和 CIVITAI_API_TOKEN 由服务器提供，请将工作流中的相应密钥参数留空。

文件输入限于 ComfyUI 的 input、output、temp 及明确的节点工作目录。图像保存请使用 output 下的相对路径。文本文件可放入 Bjornulf/Text，LoRA 路径仅接受已注册 loras 目录的 safetensors 文件。CivitAI 预览从包内目录读取，安装不创建或替换 input 软链。清除种子、重置文件计数器和重置聊天历史的无认证 HTTP 路由已移除。旧版页面中这些按钮可能不可用。部署方应对 ComfyUI 访问实施认证并隔离用户目录。

来源及作者信息保留在 PACKAGING.md、pyproject.toml 和原始源文件中。此快照未附根许可证文本。
