from setuptools import find_packages, setup

from imgtools import __version__

setup(
    name="tools-cli",
    version=__version__,
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[
        "typer[all]>=0.9.0",
        "Pillow>=10.0.0",
        "qrcode[pil]>=7.4",
        "rembg[cpu]>=2.0.50",
        "rich>=13.0.0",
    ],
    entry_points={
        "console_scripts": [
            "tools-cli=imgtools.main:main",
        ],
    },
)
