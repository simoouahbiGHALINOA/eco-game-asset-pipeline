"""Validate game asset manifests before build processing."""

from dataclasses import dataclass
from pathlib import PurePosixPath

SUPPORTED_KINDS = frozenset({"model", "texture", "audio", "animation"})


@dataclass(frozen=True)
class Asset:
    asset_id: str
    path: str
    kind: str


def validate_assets(assets: list[Asset]) -> list[Asset]:
    """Return valid assets or raise ValueError with the first invalid field."""
    seen: set[str] = set()
    for asset in assets:
        if not asset.asset_id.strip():
            raise ValueError("asset_id must not be empty")
        if asset.asset_id in seen:
            raise ValueError(f"duplicate asset_id: {asset.asset_id}")
        seen.add(asset.asset_id)
        candidate = PurePosixPath(asset.path)
        if not asset.path or candidate.is_absolute() or ".." in candidate.parts:
            raise ValueError(f"asset path must stay within the project: {asset.path}")
        if "\\" in asset.path:
            raise ValueError(f"asset path must use portable separators: {asset.path}")
        if asset.kind not in SUPPORTED_KINDS:
            raise ValueError(f"unsupported asset kind: {asset.kind}")
    return list(assets)
