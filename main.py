import re
import shutil
from pathlib import Path
from collections import deque

ROOT = Path(r"D:\monorepo").resolve()
START = (ROOT / r"src\feature").resolve()
OUT = Path(r"D:\out").resolve()

CODE_EXT = {".ts", ".tsx", ".js", ".jsx"}
STYLE_EXT = {".css", ".scss", ".sass", ".less"}
ASSET_EXT = {".svg", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".json"}

ALL_EXT = CODE_EXT | STYLE_EXT | ASSET_EXT

IMPORT_RE = re.compile(r'(?:import|export).*?from\s+[\'"](.+?)[\'"]')
CSS_RE = re.compile(r'@import\s+[\'"](.+?)[\'"]')

visited = set()
queue = deque()
packages = set()
missing = []

def is_pkg(x): return not x.startswith(".") and not x.startswith("/")

def read_imports(f):
    t = f.read_text("utf8", errors="ignore")
    if f.suffix == ".css":
        return CSS_RE.findall(t)
    return IMPORT_RE.findall(t) + CSS_RE.findall(t)

def resolve(base, imp):
    if is_pkg(imp):
        packages.add(imp.split("/")[0] if not imp.startswith("@") else "/".join(imp.split("/")[:2]))
        return None

    c = (base.parent / imp).resolve()

    for ext in ALL_EXT:
        if c.with_suffix(ext).exists():
            return c.with_suffix(ext)

    for ext in ALL_EXT:
        idx = c / ("index" + ext)
        if idx.exists():
            return idx

    return None

# init
for f in START.rglob("*"):
    if f.suffix in CODE_EXT:
        queue.append(f.resolve())

while queue:
    f = queue.pop()
    if f in visited:
        continue
    visited.add(f)

    for imp in read_imports(f):
        r = resolve(f, imp)

        if r:
            if r.suffix in CODE_EXT or r.suffix in STYLE_EXT:
                queue.append(r)
        else:
            if is_pkg(imp):
                continue
            missing.append({"file": str(f.relative_to(ROOT)), "import": imp})

# copy
for f in visited:
    try:
        rel = f.relative_to(ROOT)
    except:
        continue
    dst = OUT / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(f, dst)

print("files:", len(visited))
print("packages:", sorted(packages))
print("missing:", len(missing))
