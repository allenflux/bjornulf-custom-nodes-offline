# Bjornulf Custom Nodes

[简体中文](README.md) · English

## About

Combine prompt editing, LoRA selection, mask refinement and audiovisual tools in a single workflow.

**Features**

- Expand and feather each edge of a rectangular mask independently
- Keep the largest masks in a selection
- Edit prompts, select LoRAs and preview audio

<a name="catalog"></a>

[Browse all 162 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Feather each edge of a rectangular mask</summary>

1. Connect the source mask.
2. Expand the bounding rectangle.
3. Feather each edge independently.
4. Output the softened mask.

Nodes · [👺➜▢ Convert mask to rectangle (with Blur)](docs-en/ports-07.md#node-61)

![Feather each edge of a rectangular mask (Chinese diagram)](docs-cn/art/workflow.svg)

![👺➜▢ Convert mask to rectangle (with Blur) wiring diagram](docs-cn/art/node-061.svg)

</details>

<details>
<summary>Count blank lines</summary>

Line numbering includes the blank line between `one` and `third line`.

Example node · [🔢 Add line numbers](docs-en/ports-12.md#node-118)

![Count blank lines](docs-cn/art/node-118.svg)

</details>

## ComfyUI workflow

[Count blank lines · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/137-numbered-lines.json)

The preview should contain `3 | third line`.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install bjornulf-custom-nodes-offline@1.1.13 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `👺➜▢ Convert mask to rectangle (with Blur)`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [Original documentation](README.md#original)
