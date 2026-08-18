def sum_of_multiples(limit, multiples):
    unique_multiples = set()
    
    for multiple in multiples:
        if multiple > 0:
            current_multiple = multiple
            while current_multiple < limit:
                unique_multiples.add(current_multiple)
                current_multiple += multiple
    
    return sum(unique_multiples)
