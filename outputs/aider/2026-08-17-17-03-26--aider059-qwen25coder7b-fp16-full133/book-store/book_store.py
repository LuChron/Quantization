from collections import Counter

def total(basket):
    # Define the price per book
    book_price = 8
    
    # Define the discount rates
    discounts = {
        1: 0,
        2: 0.05,
        3: 0.10,
        4: 0.20,
        5: 0.25
    }
    
    # Count the occurrences of each book
    book_counts = Counter(basket)
    
    # Initialize total cost
    total_cost = 0
    
    # Create a list of all unique books
    unique_books = list(book_counts.keys())
    
    while unique_books:
        # Form a group of up to 5 unique books
        group = []
        for _ in range(5):
            if unique_books:
                group.append(unique_books.pop())
        
        # Calculate the number of books in the group
        group_size = len(group)
        
        # Apply the discount for the group size
        total_cost += group_size * book_price * (1 - discounts[group_size])
    
    return total_cost
