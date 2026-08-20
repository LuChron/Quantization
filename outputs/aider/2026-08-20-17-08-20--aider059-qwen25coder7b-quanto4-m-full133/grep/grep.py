import re

def grep(pattern, flags, files):
    results = []
    
    # Convert pattern to regex if -i flag is used
    if '-i' in flags:
        pattern = re.compile(re.escape(pattern), re.IGNORECASE)
    else:
        pattern = re.compile(re.escape(pattern))
    
    # Process each file
    for file_name in files:
        with open(file_name, 'r') as file:
            lines = file.readlines()
        
        # Check if -x flag is used
        if '-x' in flags:
            matched_lines = [line.strip() for line in lines if pattern.fullmatch(line.strip())]
        else:
            matched_lines = [line.strip() for line in lines if pattern.search(line.strip())]
        
        # Add matched lines to results
        if matched_lines:
            if '-l' in flags:
                results.append(file_name)
                break  # Stop after finding the first match
            else:
                for i, line in enumerate(matched_lines):
                    if '-n' in flags:
                        results.append(f"{file_name}:{i+1}:{line}")
                    else:
                        results.append(f"{file_name}:{line}")
    
    # If -v flag is used, invert the results
    if '-v' in flags:
        all_lines = set()
        for file_name in files:
            with open(file_name, 'r') as file:
                all_lines.update((f"{file_name}:{line.strip()}" for line in file.readlines()))
        results = list(all_lines - set(results))
    
    # Join the results into a single string
    return '\n'.join(results)
