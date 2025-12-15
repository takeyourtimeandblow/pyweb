import argparse

class ParseKwargs(argparse.Action):
    def __call__(self, parser, namespace, values, option_string=None):
        # Ensure the attribute is a dictionary
        if getattr(namespace, self.dest) is None:
            setattr(namespace, self.dest, {})
        
        # Split each value into key and value and add to the dictionary
        for value in values:
            try:
                key, val = value.split('=')
                getattr(namespace, self.dest)[key] = val
            except ValueError:
                parser.error(f"Invalid key-value pair format: {value}. Use key=value format.")

parser = argparse.ArgumentParser(description='Example with key-value pairs.')
parser.add_argument('-s', '--sorted', action='store_true', help='Sort the parameters')
parser.add_argument('--params', nargs='*', action=ParseKwargs, help='Key-value pairs in the format key=value')

args = parser.parse_args()

print(f"Sorted: {args.sorted}")
print(f"Parameters: {args.params}")

# Example of how to use the parameters in your script
if args.params:
    for key, value in args.params.items():
        print(f"  {key}: {value}")

