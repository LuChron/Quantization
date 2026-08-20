from collections import Counter

def total(basket):
    # Define the price per book
    price_per_book = 8
    
    # Define the discount rates
    discount_rates = {
        1: 0,
        2: 0.05,
        3: 0.10,
        4: 0.20,
        5: 0.25
    }
    
    # Count the occurrences of each book
    book_counts = Counter(basket)
    
    # Initialize the total cost
    total_cost = 0
    
    # Iterate over each unique book and its count
    for book, count in book_counts.items():
        # Calculate the number of complete groups of 5 books
        num_complete_groups = count // 5
        
        # Calculate the remaining books after forming complete groups of 5
        remaining_books = count % 5
        
        # Calculate the cost for the complete groups of 5
        total_cost += num_complete_groups * 5 * price_per_book * (1 - discount_rates[num_complete_groups])
        
        # Add the cost of the remaining books
        total_cost += remaining_books * price_per_book
    
    return total_cost
