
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

class ImageMaskCutter:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "mask": ("MASK",),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "cut_image"

    CATEGORY = "Bjornulf"

    def cut_image(self, image, mask):
        print(f"Image shape: {image.shape}")
        print(f"Mask shape: {mask.shape}")

        # Check if image channels are in the last dimension
        if image.shape[-1] == 3 or image.shape[-1] == 4:
            # Move channels to second dimension
            image = image.permute(0, 3, 1, 2)

        # Ensure image and mask have compatible dimensions
        if image.shape[2:] != mask.shape[1:]:
            raise ValueError(f"Image and mask must have compatible dimensions. Got image shape {image.shape} and mask shape {mask.shape}")

        # Convert mask to float and ensure it's in the range [0, 1]
        mask = mask.float()
        mask = torch.clamp(mask, 0, 1)

        # If image is RGB, convert to RGBA
        if image.shape[1] == 3:
            alpha = _om.guarded_ones((image.shape[0], 1, image.shape[2], image.shape[3]), device=image.device)
            image = _om.guarded_cat([image, alpha], dim=1)

        # Use the mask as the alpha channel
        image[:, 3:4, :, :] = mask.unsqueeze(1)

        # Move channels back to the last dimension
        cut_image = image.permute(0, 2, 3, 1)

        return (cut_image,)