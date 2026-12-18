"""Stockage local des fichiers Library. L'empreinte nomme le fichier ; pas d'écrasement."""

from __future__ import annotations

from pathlib import Path
from typing import Dict, Optional

from asset_ia.errors import PRECONDITION_FAILED, AssetError


class BlobStore:
    def __init__(self, root: Optional[Path] = None) -> None:
        self.root = Path(root) if root is not None else None
        if self.root is not None:
            self.root.mkdir(parents=True, exist_ok=True)
        self._memory: Dict[str, bytes] = {}

    def put(self, digest: str, data: bytes, suffix: str) -> str:
        name = f"{digest}{suffix}"
        if self.root is None:
            existing = self._memory.get(name)
            if existing is not None and existing != data:
                raise AssetError(PRECONDITION_FAILED, "collision d'empreinte")
            self._memory[name] = data
            return f"memory:{name}"
        path = self.root / name
        if path.exists() and path.read_bytes() != data:
            raise AssetError(PRECONDITION_FAILED, "collision d'empreinte")
        path.write_bytes(data)
        return str(path)
