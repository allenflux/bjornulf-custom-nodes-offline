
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

class GrayscaleTransform:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "preserve_alpha": ("BOOLEAN", {"default": False}),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "transform_to_grayscale"

    CATEGORY = "Bjornulf"

    def transform_to_grayscale(self, image, preserve_alpha):
        # Check if the image has an alpha channel
        has_alpha = image.shape[3] == 4

        # Extract RGB channels
        rgb = image[:, :, :, :3]

        # Convert to grayscale using the luminosity method
        # Weights are based on human perception of color
        grayscale = 0.2989 * rgb[:,:,:,0] + 0.5870 * rgb[:,:,:,1] + 0.1140 * rgb[:,:,:,2]
        
        # Expand dimensions to match original shape
        grayscale = grayscale.unsqueeze(-1).repeat(1, 1, 1, 3)

        if has_alpha and preserve_alpha:
            # If the original image had an alpha channel and we want to preserve it
            alpha = image[:, :, :, 3:4]
            result = _om.guarded_cat([grayscale, alpha], dim=3)
        else:
            result = grayscale

        return (result,)