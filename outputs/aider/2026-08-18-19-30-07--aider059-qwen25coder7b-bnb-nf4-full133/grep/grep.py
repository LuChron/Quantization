import re
import sys

def grep(pattern, flags, files):
    results = []
    
    # Helper function to check if a line matches the pattern
    def matches(line, pattern, ignore_case=False, full_line=False):
        if ignore_case:
            pattern = pattern.lower()
            line = line.lower()
        
        if full_line:
            return line.strip() == pattern
        else:
            return pattern in line
    
    # Process each file
    for file_name in files:
        try:
            with open(file_name, 'r') as file:
                lines = file.readlines()
                
                for i, line in enumerate(lines):
                    if matches(line, pattern, '-i' in flags, '-x' in flags):
                        if '-n' in flags:
                            results.append(f"{file_name}:{i+1}:{line.strip()}")
                        elif '-l' not in flags:
                            results.append(f"{file_name}:{line.strip()}" if file_name else line.strip())
        except FileNotFoundError:
            if '-l' not in flags:
                results.append(f"No such file: '{file_name}'")
    
    # Handle -l flag
    if '-l' in flags:
        results = [f"{file_name}" for file_name in files if any(matches(line, pattern, '-i' in flags, '-x' in flags) for line in open(file_name, 'r').readlines())]
    
    # Handle -v flag
    if '-v' in flags:
        results = [line for line in results if ':' not in line]
    
    # Join results into a single string
    return '\n'.join(results)

if __name__ == '__main__':
    if len(sys.argv) < 4:
        print("Usage: grep.py <pattern> <flags> <files>")
        sys.exit(1)
    
    pattern = sys.argv[1]
    flags = sys.argv[2].split(',')
    files = sys.argv[3:]
    
    results = grep(pattern, flags, files)
    
    print(results)
