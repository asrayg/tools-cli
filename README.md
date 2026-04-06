# tools-cli

A CLI toolkit for image utilities: background removal, QR code generation, and more.

## Install

```bash
# Clone and install globally (works from any directory)
git clone https://github.com/asrayg/tools-cli.git
cd tools-cli
pip install -e .
```

This installs the `tools-cli` command globally — run it from anywhere.

> **Note:** The first time you run `remove-bg`, rembg will download the U2Net model (~170 MB). Subsequent runs are instant.

## Commands

### Remove background

```bash
# Transparent background (default)
tools-cli remove-bg --input photo.jpg --output clean.png

# White background
tools-cli remove-bg -i photo.jpg -o clean.png --bg white

# Overwrite existing output
tools-cli remove-bg -i photo.jpg -o clean.png --overwrite --verbose
```

### Batch remove background

```bash
# Process all images in a folder
tools-cli batch-remove-bg --folder ./photos

# Custom output directory + white background
tools-cli batch-remove-bg -f ./photos -o ./cleaned --bg white --verbose
```

### Generate QR code

```bash
# Basic QR code
tools-cli qr --text "https://example.com" --output code.png

# Custom size and border
tools-cli qr -t "Hello, world!" -o hello.png --size 15 --border 2
```

### Version

```bash
tools-cli version
```

## Project structure

```
imgtools/
├── __init__.py          # Version
├── main.py              # CLI entry point
├── commands/
│   ├── remove_bg.py     # remove-bg + batch-remove-bg
│   └── qr.py            # QR code generation
└── utils/
    ├── image.py          # File validation helpers
    └── console.py        # Styled terminal output
```

## Supported formats

PNG, JPG, JPEG, WEBP (input). Output is always PNG.

## Future ideas

- **Image resizing / thumbnailing** — bulk resize for web
- **Format conversion** — batch convert between formats
- **Image compression** — optimize file size with quality control
- **Watermarking** — overlay text or logo watermarks
- **API-based background removal** — swap in remove.bg or Clipdrop for higher quality
- **Color palette extraction** — pull dominant colors from an image
- **EXIF stripping** — remove metadata for privacy
- **Image diffing** — visual diff between two images
