from config import *
from collections import deque
from scanner import first_run
from queue_loop import queue_loop
from copier import copy_file

queue = deque()
visited = set()
to_copy = set()
packages = set()


def main():
    first_run()

    queue_loop()

    for file in to_copy:
        copy_file(file)

    print("Done")
