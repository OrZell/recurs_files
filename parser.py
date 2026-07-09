from pathlib import Path
# from config import EXPORT_FROM_REGEX, IMPORT_FROM_REGEX, DYNAMIC_IMPORT_REGEX, SIDE_EFFECT_IMPORT_REGEX
from config import EXPORT_FROM_REGEX, IMPORT_REGEX

def parse_imports(file_path: Path):

    try:
        text = file_path.read_text(encoding="utf-8")
    except:
        return []

    imports: list[Path] = []
    imports.extend(EXPORT_FROM_REGEX.findall(text))
    imports.extend(IMPORT_REGEX.findall(text))
    # imports.extend(DYNAMIC_IMPORT_REGEX.findall(text))
    # imports.extend(SIDE_EFFECT_IMPORT_REGEX.findall(text))

    return imports