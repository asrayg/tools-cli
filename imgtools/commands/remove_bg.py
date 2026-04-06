from pathlib import Path
from typing import Annotated

import typer
from PIL import Image

from imgtools.utils.console import error, info, success, verbose
from imgtools.utils.image import (
    SUPPORTED_FORMATS,
    ensure_parent_dir,
    resolve_output_path,
    validate_input_path,
)

app = typer.Typer()

BgChoice = Annotated[
    str,
    typer.Option(
        "--bg",
        help="Background style: 'transparent' or 'white'.",
    ),
]


def _remove_background(input_path: Path, output_path: Path, bg: str, is_verbose: bool) -> None:
    """Core background removal logic. Isolated so the provider can be swapped later."""
    # Lazy import — rembg pulls in onnxruntime/numpy which can be slow or break
    # for unrelated commands like `qr`
    from rembg import remove

    verbose(f"Loading {input_path}", is_verbose)
    img = Image.open(input_path).convert("RGBA")

    verbose("Running background removal (rembg)...", is_verbose)
    result: Image.Image = remove(img)  # type: ignore[assignment]

    if bg == "white":
        verbose("Compositing onto white background", is_verbose)
        white_bg = Image.new("RGBA", result.size, (255, 255, 255, 255))
        white_bg.paste(result, mask=result.split()[3])
        result = white_bg.convert("RGB")

    ensure_parent_dir(output_path)
    result.save(output_path)
    success(f"Saved to {output_path}")


@app.command()
def remove_bg(
    input: Annotated[Path, typer.Option("--input", "-i", help="Path to input image.")] = ...,  # type: ignore[assignment]
    output: Annotated[
        Path | None,
        typer.Option("--output", "-o", help="Path for output image. Defaults to <input>_nobg.png."),
    ] = None,
    bg: BgChoice = "transparent",
    overwrite: Annotated[bool, typer.Option("--overwrite", help="Overwrite output if it exists.")] = False,
    is_verbose: Annotated[bool, typer.Option("--verbose", "-v", help="Show detailed output.")] = False,
) -> None:
    """Remove the background from an image."""
    try:
        validate_input_path(input)
        out = resolve_output_path(input, output, suffix="_nobg")

        if out.exists() and not overwrite:
            error(f"Output file already exists: {out}  (use --overwrite to replace)")
            raise typer.Exit(1)

        if bg not in ("transparent", "white"):
            error("--bg must be 'transparent' or 'white'")
            raise typer.Exit(1)

        _remove_background(input, out, bg, is_verbose)
    except (FileNotFoundError, ValueError) as exc:
        error(str(exc))
        raise typer.Exit(1)


@app.command()
def batch_remove_bg(
    folder: Annotated[Path, typer.Option("--folder", "-f", help="Folder containing images.")] = ...,  # type: ignore[assignment]
    output_dir: Annotated[
        Path | None,
        typer.Option("--output-dir", "-o", help="Output directory. Defaults to <folder>/nobg/."),
    ] = None,
    bg: BgChoice = "transparent",
    overwrite: Annotated[bool, typer.Option("--overwrite", help="Overwrite existing outputs.")] = False,
    is_verbose: Annotated[bool, typer.Option("--verbose", "-v", help="Show detailed output.")] = False,
) -> None:
    """Remove backgrounds from all supported images in a folder."""
    if not folder.is_dir():
        error(f"Not a directory: {folder}")
        raise typer.Exit(1)

    out_dir = output_dir or folder / "nobg"
    out_dir.mkdir(parents=True, exist_ok=True)

    files = sorted(
        p for p in folder.iterdir() if p.suffix.lower() in SUPPORTED_FORMATS
    )

    if not files:
        error(f"No supported images found in {folder}")
        raise typer.Exit(1)

    info(f"Processing {len(files)} image(s) → {out_dir}")

    for img_path in files:
        out_path = out_dir / f"{img_path.stem}_nobg.png"
        if out_path.exists() and not overwrite:
            verbose(f"Skipping {img_path.name} (output exists)", is_verbose)
            continue
        try:
            _remove_background(img_path, out_path, bg, is_verbose)
        except Exception as exc:
            error(f"Failed on {img_path.name}: {exc}")

    success("Batch processing complete.")
