import re
import sys

def grep(pattern, flags, files):
    results = [""]  # Initialize with an empty string
    pattern_re = re.compile(pattern, re.IGNORECASE if '-i' in flags else 0)

    for file_name in files:
        try:
            with open(file_name, 'r') as file:
                lines = file.readlines()
                for line_number, line in enumerate(lines, start=1):
                    if '-x' in flags and pattern_re.fullmatch(line.strip()):
                        results.append((file_name, line_number, line.strip()))
                    elif not '-x' in flags and pattern_re.search(line):
                        results.append((file_name, line_number, line.strip()))
        except FileNotFoundError:
            print(f"{file_name}: No such file or directory", file=sys.stderr)
            continue

    if '-l' in flags:
        file_names_with_matches = set()
        for file_name, _, _ in results[1:]:
            file_names_with_matches.add(file_name)
        for file_name in file_names_with_matches:
            print(file_name)
    else:
        for result in results[1:]:
            if result:
                if '-n' in flags:
                    print(f"{result[0]}:{result[1]}:{result[2]}")
                else:
                    print(f"{result[0]}:{result[2]}")

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Simple grep implementation')
    parser.add_argument('pattern', help='The string to search for')
    parser.add_argument('-n', action='store_true', help='Prepend line number and colon to each line')
    parser.add_argument('-l', action='store_true', help='Output only file names containing matches')
    parser.add_argument('-i', action='store_true', help='Case-insensitive matching')
    parser.add_argument('-v', action='store_true', help='Invert matching')
    parser.add_argument('-x', action='store_true', help='Match entire line')
    parser.add_argument('files', nargs='+', help='Files to search')

    args = parser.parse_args()
    grep(args.pattern, [flag for flag in vars(args) if args.__dict__[flag]], args.files)
