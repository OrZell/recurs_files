from config import *
from utils import to_copy
from scanner import first_run
from queue_loop import queue_loop
from copier import copy_file



def main():
    first_run()

    queue_loop()

    return
    for file in to_copy:
        copy_file(file)

    print("Done")

main()
