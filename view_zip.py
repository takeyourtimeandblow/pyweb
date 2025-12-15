import os
from file_list import size_of_file

from zipfile import ZipFile

import sys

def print_tree(tree, level=0) -> None:
        for name, value in sorted(tree.items()):
            indent = "  " * level
            if isinstance(value, dict):
                print(f"{indent}{name}")
                print_tree(value, level + 1)
            else:
                print(f"{indent}{size_of_file(name, value)}")

def main():
    if len(sys.argv) < 2:
        return
    
    archive_path = sys.argv[1]
    file_tree = {}
    
    with ZipFile(archive_path, 'r') as zf:
        for file_info in zf.infolist():
            path = file_info.filename
            if path.endswith('/'):
                continue
            parts = path.split('/')
            current = file_tree
            for part in parts[:-1]:
                if part not in current:
                    current[part] = {}
                current = current[part]
            current[parts[-1]] = file_info.file_size
    
    print_tree(file_tree)

if __name__ == "__main__":
    main()
