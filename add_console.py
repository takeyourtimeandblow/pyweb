import sys

try:
    if len(sys.argv) != 3:
        raise ValueError('No of args must be 2')
    
    print(int(sys.argv[1]) + int(sys.argv[-1]))
    
except Exception as e:
    print(e)