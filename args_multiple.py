import sys

if len(sys.argv) > 1:
    print(*sys.argv[1:], sep='\n', end='\n-ENDOF ARGS')
else:
    print("NO ARGS")