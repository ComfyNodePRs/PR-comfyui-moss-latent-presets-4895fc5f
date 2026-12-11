# MOSS Latent Preset

A ComfyUI custom node that creates an empty latent for MOSS-Image. Choose from nine square, portrait, and landscape presets at roughly 1, 2, and 4 megapixels.

## Installation

### ComfyUI Manager

Open **Manager**, search for **MOSS Latent Preset**, and install the package. Restart ComfyUI, then search for **MOSS Latent Preset** in the node menu.

### Manual installation

From your ComfyUI directory, run:

```bash
git clone https://github.com/TipsyAI/comfyui-moss-latent-presets.git custom_nodes/comfyui-moss-latent-presets
```

Restart ComfyUI. The node uses the PyTorch installation that comes with your ComfyUI setup.

## Usage

1. Add **MOSS Latent Preset** from the `latent` category.
2. Select a resolution from the **preset** dropdown and choose a **batch_size**. Start with `1`.
3. Connect the **LATENT** output to the `latent_image` input of the sampler in your MOSS-Image workflow.

If you’re replacing an existing empty latent node in a MOSS-Image workflow, connect **MOSS Latent Preset** to the same sampler input.

## Resolution presets

Dimensions are shown as width × height. Megapixel labels are approximate.

| Orientation | 1 MP | 2 MP | 4 MP |
| --- | --- | --- | --- |
| Square | 1024 × 1024 | 1440 × 1440 | 2048 × 2048 |
| Portrait | 832 × 1216 | 1248 × 1824 | 1664 × 2432 |
| Landscape | 1216 × 832 | 1824 × 1248 | 2432 × 1664 |

Larger presets and batch sizes use more memory during generation.

## License

[GNU General Public License v3.0](LICENSE)
