from collections import Counter

def total(basket):
    # Define the price per book
    price_per_book = 8
    
    # Define the discounts for different numbers of unique books
    discounts = {
        1: 0,
        2: 0.05,
        3: 0.10,
        4: 0.20,
        5: 0.25
    }
    
    # Count the occurrences of each book title
    book_counts = Counter(basket)
    
    # Initialize total price
    total_price = 0
    
    # Function to calculate the price for a given set of books
    def calculate_group_price(group_count):
        return group_count * price_per_book * (1 - discounts[group_count])
    
    # Process each unique book title
    while book_counts:
        # Create a list to hold the counts of books in the current group
        group_counts = []
        
        # Try to form groups of up to 5 books
        for _ in range(5):
            if book_counts:
                book_title, count = book_counts.popitem()
                group_counts.append(count)
        
        # Calculate the price for the current group
        group_price = calculate_group_price(len(group_counts))
        
        # Add the group price to the total price
        total_price += group_price
    
    return total_price
