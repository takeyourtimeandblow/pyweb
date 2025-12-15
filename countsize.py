import os
import sys

from file_list import size_of_file

def sorted_dir_sizes(fpath='.\\', rev=False) -> list:
    """
    Generates list of tuples of files (folders) and sizes in byte.
    """
    fs_info = []
    for f in os.listdir(fpath):
        if os.path.isfile(fpath + f):
            fs_info.append((f, os.path.getsize(fpath + f)))
        elif os.path.isdir(fpath + f):
            fs_info.append((f + '\\', get_directory_size(fpath + f)))
    
    #fs_info = [(f, os.path.getsize(fpath + f)) for f in files]
    
    return sorted(fs_info, key=lambda x: x[1], reverse=rev)
    
def get_directory_size(path='.') -> int:
    """
    Calculates the total size of a directory, including all files and subdirectories.

    Args:
        path (str): The path to the directory. Defaults to the current directory.

    Returns:
        int: The total size of the directory in bytes.
    """
    total_size = 0
    for dirpath, dirnames, filenames in os.walk(path):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            # Skip if it is a symbolic link to avoid infinite loops and incorrect size calculations
            if not os.path.islink(fp):
                total_size += os.path.getsize(fp)
    return total_size

if __name__ == '__main__':

    if len(sys.argv) < 2:
        print('no path given. Using ".\\"...\n')
        for n, s in sorted_dir_sizes(rev=True):
            print(size_of_file(n, s))
    else:
        path = sys.argv[1] # PATH TO FOLDER
        if not path.endswith('\\'):
            path += '\\'
        for n, s in sorted_dir_sizes(path, True):
            print(size_of_file(n, s))
            