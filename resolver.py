from pathlib import Path
from config import ALL_EXT, ALIASES
from utils import packages

def resolve_import(current_file: Path, import_path: str):
    flag = False
    for alias in ALIASES:
        if str(import_path).startswith(alias):
            import_path = str(import_path).replace(alias, str(ALIASES[alias]))
            flag = True
            
    if not flag and not import_path.startswith("."):
        # packages.add(import_path)
        return None

    base = (current_file.parent / import_path).resolve()

    for ext in ALL_EXT:
        if base.with_suffix(ext).exists():
            return base.with_suffix(ext)

    for ext in ALL_EXT:
        idx = base / ("index" + ext)
        if idx.exists():
            return idx

    return None