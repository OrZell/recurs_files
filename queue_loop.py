from utils import queue, visited, to_copy, packages
from parser import parse_imports
from resolver import resolve_import
from pathlib import Path

def queue_loop():
    while queue:

        current_file: Path = queue.pop()

        if current_file in visited:
            continue

        if current_file not in to_copy:
            to_copy.add(current_file)

        visited.add(current_file)

        imports = parse_imports(current_file)

        for imp in imports:

            # target = resolve_import(current_file, imp)

            # if target and target not in visited:
            #     queue.append(target)
            if imp:
                packages.add(imp)
        print(packages)