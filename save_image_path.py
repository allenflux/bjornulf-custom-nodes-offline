from . import _offline_paths as _safe
import os
import numpy as np
from PIL import Image
import json
from PIL.PngImagePlugin import PngInfo

class SaveImagePath:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE", {"forceInput": True}),
                "path": ("STRING", {"default": "./output/default.png"}),
            },
            "hidden": {"prompt": "PROMPT", "extra_pnginfo": "EXTRA_PNGINFO"},
        }

    FUNCTION = "save_image_path"
    RETURN_TYPES = ()
    OUTPUT_NODE = True
    CATEGORY = "Bjornulf"

    def save_image_path(self, image, path, prompt=None, extra_pnginfo=None):
        # Ensure the output directory exists
        path = _safe.output(path, {".png"})
        os.makedirs(os.path.dirname(path), exist_ok=True)

        # Convert the image from ComfyUI format to PIL Image
        i = 255. * image.cpu().numpy()

        # Reshape the image if it's not in the expected format, remove any leading dimensions of size 1
        if i.ndim > 3:
            i = np.squeeze(i)
        # Ensure the image is 3D (height, width, channels)
        if i.ndim == 2:
            i = i[:, :, np.newaxis]  # Add a channel dimension if it's missing

        img = Image.fromarray(np.clip(i, 0, 255).astype(np.uint8))

        # Create PngInfo object for metadata
        metadata = PngInfo()
        if prompt is not None:
            metadata.add_text("prompt", json.dumps(prompt))
        if extra_pnginfo is not None:
            for k, v in extra_pnginfo.items():
                metadata.add_text(k, json.dumps(v))

        # Save the image with metadata, overwriting if it exists
        img.save(path, format="PNG", pnginfo=metadata)

        print(f"Image saved as: {path}")

        return {"ui": {"images": [{"filename": os.path.basename(path), "subfolder": os.path.relpath(os.path.dirname(path),_safe.folder_paths.get_output_directory()).replace(os.sep,"/"), "type": "output"}]}}