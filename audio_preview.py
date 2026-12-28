from . import _offline_paths as _safe
import os
import shutil
import time
import uuid
import urllib.request
import urllib.parse

class AudioPreview:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "audio_path": ("STRING", {"default": ""}),
                "autoplay": ("BOOLEAN", {"default": False}),
                "loop": ("BOOLEAN", {"default": False}),
            }
        }

    RETURN_TYPES = ()
    FUNCTION = "preview_audio"
    CATEGORY = "audio"
    OUTPUT_NODE = True

    def preview_audio(self, audio_path, autoplay, loop):
        audio_path = _safe.media(audio_path)
        try:
            # Validate input
            if not audio_path or not isinstance(audio_path, str) or not audio_path.strip():
                raise ValueError("No valid audio path provided.")

            # Set up destination directory
            dest_dir = os.path.join("temp", "Bjornulf")
            os.makedirs(dest_dir, exist_ok=True)

            # Generate unique filename components
            timestamp = int(time.time())
            uuid_str = str(uuid.uuid4()).replace('-', '')[:8]  # Short unique string
            base_name = "Bjornulf"

            if audio_path.startswith("http://") or audio_path.startswith("https://"):
                # Handle URL input
                parsed_url = urllib.parse.urlparse(audio_path)
                path = parsed_url.path
                ext = os.path.splitext(path)[1]
                if not ext:
                    raise ValueError("URL does not have a file extension.")
                dest_name = f"{base_name}_{timestamp}_{uuid_str}{ext}"
                dest_path = os.path.join(dest_dir, dest_name)
                if ext.lower() not in {".wav", ".mp3", ".ogg", ".flac", ".m4a", ".aac", ".opus", ".webm"}:
                    raise ValueError(f"Unsupported audio file extension: {ext!r}")
                try:
                    from ._safe_net import bounded_download_to_file
                    bounded_download_to_file(
                        audio_path, dest_path,
                        connect_timeout=10, read_timeout=30, total_timeout=90,
                        max_bytes=128 * 1024 * 1024, allow_redirects=False, trust_env=False,
                        validate_ssrf=True, allow_env_vars=("BJORNULF_ALLOWED_URL_HOSTS",), block_private=True,
                    )
                except Exception as e:
                    raise ValueError(f"Failed to download audio from URL: {e}")
            else:
                # Handle local file input (strictly confined to ComfyUI media directories)
                audio_path = _safe.media(audio_path, {".wav", ".mp3", ".ogg", ".flac", ".m4a", ".aac", ".opus", ".webm"})
                ext = os.path.splitext(audio_path)[1]
                dest_name = f"{base_name}_{timestamp}_{uuid_str}{ext}"
                dest_path = os.path.join(dest_dir, dest_name)
                shutil.copy2(audio_path, dest_path)

            # Return UI data for frontend
            return {
                "ui": {
                    "audio": [dest_name, "Bjornulf"],
                    "metadata": {
                        "autoplay": autoplay,
                        "loop": loop
                    }
                }
            }

        except Exception as e:
            # Handle errors gracefully
            return {
                "ui": {
                    "audio": [],
                    "error": str(e)
                }
            }