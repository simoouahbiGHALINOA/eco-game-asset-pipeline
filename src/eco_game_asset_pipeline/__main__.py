"""Run a small manifest validation example."""

from . import Asset, validate_assets


def main() -> None:
    assets = [
        Asset("hero-model", "assets/hero.glb", "model"),
        Asset("theme-audio", "assets/theme.ogg", "audio"),
    ]
    for asset in validate_assets(assets):
        print(f"valid {asset.kind}: {asset.path}")


if __name__ == "__main__":
    main()
