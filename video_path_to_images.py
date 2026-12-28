from __future__ import annotations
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
import os
import numpy as np
import torch
from PIL import Image

class VideoToImagesList:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "video_path": ("STRING", {"forceInput": True}),
                "frame_interval": ("INT", {"default": 1, "min": 1, "max": 100}),
                "max_frames": ("INT", {"default": 0, "min": 0, "max": 10000})
            }
        }
    
    RETURN_TYPES = ("IMAGE", "FLOAT", "FLOAT", "INT")
    RETURN_NAMES = ("IMAGE", "initial_fps", "new_fps", "total_frames")
    FUNCTION = "video_to_images"
    CATEGORY = "Bjornulf"

    def video_to_images(self, video_path, frame_interval=1, max_frames=0):
        try:
            import cv2
        except (ImportError,OSError) as _err:
            raise RuntimeError(f"Bjornulf 调用 video_to_images 时无法加载 {getattr(_err,'name',None) or _err}。请预置与当前 Python 和 Torch 匹配的离线运行库，详见 OFFLINE-NOTES.md。") from _err
        video_path = _safe.media(video_path)
        if not os.path.exists(video_path):
            raise FileNotFoundError(f"Video file not found: {video_path}")
        
        cap = cv2.VideoCapture(video_path)
        frame_count = 0
        images = []
        
        # Get the initial fps of the video
        initial_fps = cap.get(cv2.CAP_PROP_FPS)
        
        # Get the total number of frames in the video
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        while True:
            ret, frame = cap.read()
            if not ret or (max_frames > 0 and len(images) >= max_frames):
                break
            
            if frame_count % frame_interval == 0:
                # Convert BGR to RGB
                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                pil_image = Image.fromarray(rgb_frame)
                
                # Convert PIL Image to tensor
                tensor_image = torch.from_numpy(np.array(pil_image).astype(np.float32) / 255.0).unsqueeze(0)
                images.append(tensor_image)
            
            frame_count += 1
        
        cap.release()
        
        if not images:
            raise ValueError("No frames were extracted from the video")
        
        # Calculate the new fps
        new_fps = initial_fps / frame_interval
        
        # Stack all images into a single tensor
        return (_om.guarded_cat(images, dim=0), initial_fps, new_fps, total_frames)
