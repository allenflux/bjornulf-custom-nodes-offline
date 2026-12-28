from . import _offline_paths as _safe

# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_66f4ca07a8'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '.', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()
import torch
import os
import shutil
from PIL import Image
import numpy as np
import glob
import subprocess

class VideoPingPong:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "optional": {
                "images": ("IMAGE",),
                "video_path": ("STRING", {"default": ""}),
                "use_python_ffmpeg": ("BOOLEAN", {"default": False}),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("IMAGES",)
    FUNCTION = "pingpong_images"
    CATEGORY = "Bjornulf"

    def extract_frames(self, video_path, temp_dir, use_python_ffmpeg):
        """Extract frames from a video file using FFmpeg, preserving original settings."""
        if use_python_ffmpeg:
            try:
                import ffmpeg
                (
                    ffmpeg
                    .input(video_path)
                    .output(os.path.join(temp_dir, 'frame_%04d.png'), start_number=0)
                    .run()
                )
            except ImportError:
                raise RuntimeError("ffmpeg-python is not installed. Please install it or set use_python_ffmpeg to False.")
            except ffmpeg.Error as e:
                raise RuntimeError(f"Failed to extract frames using ffmpeg-python: {e}")
        else:
            ffmpeg_cmd = ['ffmpeg', '-i', video_path, '-start_number', '0', os.path.join(temp_dir, 'frame_%04d.png')]
            try:
                subprocess.run(ffmpeg_cmd, check=True)
            except subprocess.CalledProcessError as e:
                raise RuntimeError(f"Failed to extract frames using FFmpeg: {e}")

    def pingpong_images(self, images=None, video_path="", use_python_ffmpeg=False):
        """Generate a ping-pong sequence from images or a video file, prioritizing images if provided."""
        video_path = _safe.media(video_path)
        temp_dir = "temp_pingpong"
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
        os.makedirs(temp_dir)

        try:
            if images is not None:
                num_frames = images.shape[0]
                for i in range(num_frames):
                    img_tensor = images[i]
                    img_pil = Image.fromarray((img_tensor.cpu().numpy() * 255).astype('uint8'))
                    img_path = os.path.join(temp_dir, f"frame_{i:04d}.png")
                    img_pil.save(img_path)
            elif video_path and os.path.exists(video_path):
                self.extract_frames(video_path, temp_dir, use_python_ffmpeg)
            else:
                raise ValueError("Either images or a valid video_path must be provided")

            frame_files = sorted(glob.glob(os.path.join(temp_dir, "frame_*.png")))
            num_frames = len(frame_files)
            if num_frames == 0:
                raise RuntimeError("No frames available to process")

            pingpong_list = list(range(num_frames)) + list(range(num_frames - 2, 0, -1))

            batch_size = 10
            pingpong_tensors = []
            for i in range(0, len(pingpong_list), batch_size):
                batch = pingpong_list[i:i + batch_size]
                batch_tensors = []
                for j in batch:
                    img_path = os.path.join(temp_dir, f"frame_{j:04d}.png")
                    img_pil = Image.open(img_path)
                    img_np = np.array(img_pil).astype(np.float32) / 255.0
                    img_tensor = torch.from_numpy(img_np)
                    batch_tensors.append(img_tensor)
                    img_pil.close()
                batch_tensor = _om.guarded_stack(batch_tensors)
                pingpong_tensors.append(batch_tensor)
                del batch_tensors
                _om.guarded_cuda_empty_cache()

            pingpong_tensor = _om.guarded_cat(pingpong_tensors, dim=0)

        finally:
            shutil.rmtree(temp_dir)

        return (pingpong_tensor,)