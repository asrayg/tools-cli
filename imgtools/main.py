import typer

from imgtools import __version__
from imgtools.commands.qr import qr
from imgtools.commands.remove_bg import batch_remove_bg, remove_bg

app = typer.Typer(
    name="imgtools",
    help="A collection of image utilities: background removal, QR generation, and more.",
    add_completion=False,
    no_args_is_help=True,
)

app.command("remove-bg")(remove_bg)
app.command("batch-remove-bg")(batch_remove_bg)
app.command("qr")(qr)


@app.command("version")
def version() -> None:
    """Print the imgtools version."""
    typer.echo(f"imgtools {__version__}")


def main() -> None:
    app()


if __name__ == "__main__":
    main()
