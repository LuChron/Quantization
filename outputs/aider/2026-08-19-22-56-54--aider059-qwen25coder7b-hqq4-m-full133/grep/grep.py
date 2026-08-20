import re

def grep(pattern, flags, files):
    results = []
    
    for file_name in files:
        with open(file_name, 'r') as file:
            lines = file.readlines()
            
            for i, line in enumerate(lines):
                if '-i' in flags:
                    pattern = pattern.lower()
                    line = line.lower()
                
                if '-x' in flags:
                    if line.strip() == pattern:
                        matched_line = f"{file_name}:{i+1}:{line.strip()}" if '-n' in flags else f"{file_name}:{line.strip()}"
                        results.append(matched_line)
                elif pattern in line:
                    matched_line = f"{file_name}:{i+1}:{line.strip()}" if '-n' in flags else f"{file_name}:{line.strip()}"
                    results.append(matched_line)
        
        if '-l' in flags and not results:
            results.append(file_name)
    
    if '-v' in flags:
        # Collect all lines that do not match the pattern
        all_lines = set()
        for file_name in files:
            with open(file_name, 'r') as file:
                all_lines.update(file.readlines())
        
        non_matching_lines = [line.strip() for line in all_lines if pattern not in line]
        results = non_matching_lines
    
    # Join the results into a single string separated by newlines
    return '\n'.join(results) if results else ''
