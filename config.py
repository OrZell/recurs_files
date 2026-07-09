from pathlib import Path
import re

SOURCE_ROOT = Path(r"C:\Users\Or\MyApp")
START_FOLDER = Path(SOURCE_ROOT / r"apps\web\src")
OUTPUT_ROOT = Path(r"C:\Users\Or\MyNewApp")


CODE_EXT = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".mts", ".cts"}
STYLE_EXT = {".css", ".scss", ".sass", ".less", ".styl", ".stylus"}
ASSET_EXT = {".svg", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".json"}

SUPPORTED_EXTENSIONS = CODE_EXT | STYLE_EXT

ALL_EXT = CODE_EXT | STYLE_EXT | ASSET_EXT

# IMPORT_FROM_REGEX = re.compile(
#     r'import\s+.*?\s+from\s+[\'"](.+?)[\'"]'
# )

# EXPORT_FROM_REGEX = re.compile(
#     r'export\s+.*?\s+from\s+[\'"](.+?)[\'"]'
# )

# DYNAMIC_IMPORT_REGEX = re.compile(
#     r'import\s*\(\s*[\'"](.+?)[\'"]\s*\)'
# )

# SIDE_EFFECT_IMPORT_REGEX = re.compile(
#     r'import\s+[\'"](.+?)[\'"]'
# )

IMPORT_REGEX = re.compile(
    r'import\s+(?:type\s+)?(?:[\w*\s{},$]+?\s+from\s+)?["\']([^"\']+)["\']'
)

EXPORT_FROM_REGEX = re.compile(
    r'export\s+(?:type\s+)?(?:\*|\{[^}]+\})\s+from\s+["\']([^"\']+)["\']'
)

ALIASES = {
    '@components': SOURCE_ROOT / 'components'
}