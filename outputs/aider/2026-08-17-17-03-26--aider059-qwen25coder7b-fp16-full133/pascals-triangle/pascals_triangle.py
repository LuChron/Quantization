def rows(row_count):
    if row_count < 0:
        raise ValueError("number of rows is negative")

    if row_count == 0:
        return []
    elif row_count == 1:
        return [[1]]
    
    prev_rows = rows(row_count - 1)
    last_row = prev_rows[-1]
    new_row = [1]
    
    for i in range(len(last_row) - 1):
        new_row.append(last_row[i] + last_row[i + 1])
    
    new_row.append(1)
    prev_rows.append(new_row)
    
    return prev_rows
