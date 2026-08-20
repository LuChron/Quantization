from collections import Counter

def total(basket):
    # Prices and discounts
    book_price = 8
    discounts = {
        1: 0,
        2: 0.05,
        3: 0.10,
        4: 0.20,
        5: 0.25
    }

    # Count the occurrences of each book
    book_counts = Counter(basket)

    # Function to calculate the cost of a group of books
    def group_cost(group_size):
        return group_size * book_price * (1 - discounts[group_size])

    # Greedy algorithm to group books
    total_cost = 0
    while book_counts:
        # Select the most frequent books
        selected_books = [book for book, count in sorted(book_counts.items(), key=lambda item: item[1], reverse=True)]
        unique_books = len(set(selected_books))
        
        # Create a group of unique books
        for _ in range(unique_books):
            book_counts[selected_books.pop(0)] -= 1
        
        # Remove empty counts
        book_counts = {book: count for book, count in book_counts.items() if count > 0}
        
        # Add the cost of this group to the total cost
        total_cost += group_cost(unique_books)

    return total_cost
