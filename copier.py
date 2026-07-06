import shutil
from pathlib import Path
from config import OUTPUT_ROOT, SOURCE_ROOT

def copy_file(file_path: Path):
    relative = file_path.relative_to(SOURCE_ROOT)
    destination = (OUTPUT_ROOT / relative).resolve()

    destination.parent.mkdir(parents=True, exist_ok=True)

    shutil.copy2(file_path, destination)
    print("Copied:", relative)