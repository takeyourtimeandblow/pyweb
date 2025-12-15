import sys

arguments = {}
bool_sorted = False

if __name__ == "__main__":
    if len(sys.argv) > 1:
        args = sys.argv[1:]
        if '-s' in args:
            bool_sorted = True
            args.remove('-s')
        elif '--sorted' in args:
            bool_sorted = True
            args.remove('--sorted')
        
        for arg in args:
            if '=' in arg:
                key, val = arg.split('=', 1)
                arguments[key] = val
        if bool_sorted:
            print(*list(f'Key: {key}; Value: {val}'
                        for key, val in sorted(arguments.items())),
                        sep='\n')
        else:
            print(*list(f'Key: {key}; Value: {val}'
                        for key, val in arguments.items()),
                        sep='\n')
        
    else:
        print("No arguments provided.")
