from pathlib import Path

SUPPORTED_FORMATS = {".png", ".jpg", ".jpeg", ".webp"}


def validate_input_path(path: Path) -> Path:
    """Validate that the input file exists and is a supported format."""
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")
    if path.suffix.lower() not in SUPPORTED_FORMATS:
        raise ValueError(
            f"Unsupported format '{path.suffix}'. "
            f"Supported: {', '.join(sorted(SUPPORTED_FORMATS))}"
        )
    return path


def resolve_output_path(
    input_path: Path,
    output: Path | None,
    suffix: str = "_out",
    ext: str = ".png",
) -> Path:
    """Resolve the output path, defaulting to input name + suffix if not given."""
    if output:
        return output
    return input_path.with_name(f"{input_path.stem}{suffix}{ext}")


def ensure_parent_dir(path: Path) -> None:
    """Create parent directories if they don't exist."""
    path.parent.mkdir(parents=True, exist_ok=True)
