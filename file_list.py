import os

prefixes = (
    'K',
    'M',
    'G',
)

def size_of_file(file_name, file_size) -> str:
    """
    Returns converted string including filename and it's size
    Maximum length of filename that will be printed is 86
    length of string is ~128 letters
    """

    size_si = file_size # Size of file associated with SI metric
    prefix_si = ''
        
    size_binary = file_size # Size of file formated to binary (used in windows) (power of two (2^x))
    prefix_binary = ''
        
    i_s = 0
    while size_binary > 1023:
        if i_s >= len(prefixes): # Wow, that's huge...
            break
        size_binary /= 1024
        prefix_binary = prefixes[i_s]
        i_s += 1
            
    i_b = 0
    while size_si > 999:
        if i_b >= len(prefixes):
            break
        size_si /= 1000
        prefix_si = prefixes[i_b]
        i_b += 1
        
    size_binary = round(size_binary, 1)
    size_si = round(size_si, 1)
    
    first_part = f'\"{file_name}\":'
    if len(file_name) > 86:
        first_part = f'\"{file_name[:86]}...\":'
    if size_binary == size_si:
        last_part = f'{size_si} {prefix_si}B;'
    else:
        last_part = f'{size_si} {prefix_si}B ({size_binary} { prefix_binary +'i' if prefix_binary else ''}B);'
    #mid_part = ' ' * (128 - len(first_part) - len(last_part))
    
    #return(first_part + mid_part + last_part)
    return(f"{first_part:<95}{last_part}")

if __name__ == '__main__':
    try:
        files: list = os.listdir()
        if not files:
            raise FileNotFoundException
        for f in files:
            print(size_of_file(f, os.path.getsize(f)))
        
    except FileNotFoundException:
        print('no files:', files)