from run import queue, visited, to_copy
from parser import parse_imports
from resolver import resolve_import
from pathlib import Path

def queue_loop():
    while queue:

        current: Path = queue.popleft()

        if current in visited:
            continue

        if current not in to_copy:
            to_copy.add(current)

        visited.add(current)

        to_copy.add(current)

        imports = parse_imports(current)

        for imp in imports:

            target = resolve_import(current, imp)

            if target and target not in visited:
                queue.append(target)