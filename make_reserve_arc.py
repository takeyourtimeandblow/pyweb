import shutil
import os
import time

def make_reserve_arc(src, dest) -> None:
    """
    Creates backup of directory
    
    args:
        src - dir to copy
        dest - where to copy
    """
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    base_name = os.path.basename(src)
    archive_name = os.path.join(dest, f"{base_name}_backup_{timestamp}")

    try:
        # Create the zip archive
        shutil.make_archive(archive_name, 'zip', src)
        print(f'Backup of "{src}" created successfully at "{archive_name}.zip"')
        
    except Exception as e:
        print(f"Error creating backup: {e}")

if __name__ == '__main__':
    import sys
    if len(sys.argv) < 3:
        print('no')
        sys.exit()
    print('backuping', sys.argv[1], 'to', sys.argv[2])
    make_reserve_arc(sys.argv[1], sys.argv[2])
    