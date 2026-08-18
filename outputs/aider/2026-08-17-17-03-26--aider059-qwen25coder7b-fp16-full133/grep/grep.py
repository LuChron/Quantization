import re
import os

def grep(pattern, flags, files):
    results = []
    
    # Helper function to check if a line matches the pattern
    def matches(line, pattern, ignore_case=False, full_line=False):
        if ignore_case:
            pattern = pattern.lower()
            line = line.lower()
        
        if full_line:
            return pattern == line
        else:
            return pattern in line
    
    # Process each file
    for file in files:
        if not os.path.isfile(file):
            continue
        
        with open(file, 'r') as f:
            lines = f.readlines()
            
            # Process each line
            for i, line in enumerate(lines):
                if matches(line.strip(), pattern, '-i' in flags, '-x' in flags):
                    if '-n' in flags:
                        line = f"{i + 1}:{line}"
                    if '-l' in flags:
                        results.append(file)
                        break
                    else:
                        if file:
                            results.append(f"{file}:{line}")
                        else:
                            results.append(line)
    
    # Remove duplicates if -l flag is used
    if '-l' in flags:
        results = list(set(results))
    
    # Invert the results if -v flag is used
    if '-v' in flags:
        all_lines = set()
        for file in files:
            with open(file, 'r') as f:
                all_lines.update(f.readlines())
        results = [line for line in all_lines if line not in results]
    
    # Return results as a single string
    return '\n'.join(results)
