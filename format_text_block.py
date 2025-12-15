def format_text_block(w, h, fpath):
    txt = ''
    with open(fpath, 'r', encoding='utf-8') as file:
        txt = file.read().replace('\n', ' ')
    result = ''
    for h_i in range(h):
        result = result + txt[:w] + '\n'
        txt = txt[w:]
        
    return result


if __name__ == '__main__':
    import sys
    
    try:
        if len(sys.argv) != 6:
            raise ValueError('No of args must be 3 (-w, -h, filepath)')
        args_dict = {}
        args = sys.argv[1:]
        if '-w' in args:
            if not args[args.index('-w') + 1].isdigit():
                raise ValueError('-w has unexpected value (must be digit): ' + args[args.index('-w') + 1])
            args_dict['-w'] = int(args[args.index('-w') + 1])
            args.remove('-w')
        if '-h' in args:
            if not args[args.index('-h') + 1].isdigit():
                raise ValueError('-h has unexpected value (must be digit): ' + args[args.index('-h') + 1])
            args_dict['-h'] = int(args[args.index('-h') + 1])
            args.remove('-h')
        file = args.pop()
        
        print(format_text_block(args_dict['-w'], args_dict['-h'], file))
        
    except Exception as e:
        print(e)