import torch
from comfy import model_management

RESOLUTIONS = {
    "Square    1 megapixel (1024 x 1024)": (1024, 1024),
    "Square    2 megapixel (1440 x 1440)": (1440, 1440),
    "Square    4 megapixel (2048 x 2048)": (2048, 2048),
    "Portrait  1 megapixel ( 832 x 1216)": (832, 1216),
    "Portrait  2 megapixel (1248 x 1824)": (1248, 1824),
    "Portrait  4 megapixel (1664 x 2432)": (1664, 2432),
    "Landscape 1 megapixel (1216 x  832)": (1216, 832),
    "Landscape 2 megapixel (1824 x 1248)": (1824, 1248),
    "Landscape 4 megapixel (2432 x 1664)": (2432, 1664),
}

class MossLatentPreset:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "preset": (list(RESOLUTIONS),),
                "batch_size": ("INT", {"default": 1, "min": 1, "max": 4096}),
            }
        }

    RETURN_TYPES = ("LATENT",)
    FUNCTION = "make_latent"
    CATEGORY = "latent"

    def make_latent(self, preset, batch_size):
        width, height = RESOLUTIONS[preset]
        samples = torch.zeros(
            (batch_size, 128, height // 16, width // 16),
            device=model_management.intermediate_device(),
        )
        return ({"samples": samples},)

NODE_CLASS_MAPPINGS = {"MossLatentPreset": MossLatentPreset}
NODE_DISPLAY_NAME_MAPPINGS = {"MossLatentPreset": "MOSS Latent Preset"}
