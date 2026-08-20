import re
import sys

def grep(pattern, flags, files):
    results = []
    
    for file_name in files:
        try:
            with open(file_name, 'r') as file:
                lines = file.readlines()
                
                for i, line in enumerate(lines):
                    if '-i' in flags:
                        pattern = pattern.lower()
                        line = line.lower()
                    
                    if '-x' in flags:
                        if line.strip() == pattern:
                            if '-n' in flags:
                                results.append(f"{file_name}:{i+1}:{line.strip()}")
                            else:
                                results.append(f"{file_name}:{line.strip()}")
                    elif pattern in line:
                        if '-n' in flags:
                            results.append(f"{file_name}:{i+1}:{line.strip()}")
                        else:
                            results.append(f"{file_name}:{line.strip()}")
        
        except FileNotFoundError:
            continue
    
    if '-l' in flags:
        unique_files = set()
        for result in results:
            file_name = result.split(':')[0]
            unique_files.add(file_name)
        results = list(unique_files)
    
    if '-v' in flags:
        all_lines = set()
        for file_name in files:
            with open(file_name, 'r') as file:
                all_lines.update(line.strip() for line in file.readlines())
        
        results = [line for line in all_lines if line not in results]
    
    return '\n'.join(results)  # Join the results into a single string separated by newlines
