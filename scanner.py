from config import START_FOLDER, SUPPORTED_EXTENSIONS
from utils import queue, to_copy

def first_run():
    for file in START_FOLDER.rglob("*"):

        if file.suffix in SUPPORTED_EXTENSIONS:
            queue.append(file.resolve())

        if file.is_file():
            to_copy.add(file.resolve())