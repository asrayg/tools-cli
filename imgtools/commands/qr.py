from pathlib import Path
from typing import Annotated

import qrcode
import typer
from qrcode.image.pil import PilImage

from imgtools.utils.console import error, success, verbose
from imgtools.utils.image import ensure_parent_dir

app = typer.Typer()


@app.command()
def qr(
    text: Annotated[str, typer.Option("--text", "-t", help="Text, URL, or data to encode.")] = ...,  # type: ignore[assignment]
    output: Annotated[Path, typer.Option("--output", "-o", help="Output PNG path.")] = Path("qr.png"),
    size: Annotated[int, typer.Option("--size", "-s", help="Box size in pixels (default 10).")] = 10,
    border: Annotated[int, typer.Option("--border", "-b", help="Border width in boxes (default 4).")] = 4,
    overwrite: Annotated[bool, typer.Option("--overwrite", help="Overwrite output if it exists.")] = False,
    is_verbose: Annotated[bool, typer.Option("--verbose", "-v", help="Show detailed output.")] = False,
) -> None:
    """Generate a QR code image from text or a URL."""
    if output.exists() and not overwrite:
        error(f"Output file already exists: {output}  (use --overwrite to replace)")
        raise typer.Exit(1)

    if size < 1 or border < 0:
        error("--size must be >= 1 and --border must be >= 0")
        raise typer.Exit(1)

    verbose(f"Encoding: {text!r}", is_verbose)
    verbose(f"Box size={size}, border={border}", is_verbose)

    qr_obj = qrcode.QRCode(
        version=None,  # auto-detect
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=size,
        border=border,
    )
    qr_obj.add_data(text)
    qr_obj.make(fit=True)

    img: PilImage = qr_obj.make_image(fill_color="black", back_color="white")  # type: ignore[assignment]

    ensure_parent_dir(output)
    img.save(str(output))
    success(f"QR code saved to {output}")
