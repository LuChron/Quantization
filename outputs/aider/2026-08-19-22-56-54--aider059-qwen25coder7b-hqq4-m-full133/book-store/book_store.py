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

    # Function to calculate the minimum price for a given list of counts
    def min_price(counts, total_cost):
        while sum(counts) > 0:
            # Create a group with the maximum possible number of books
            group = []
            for i in range(5, 0, -1):
                if counts[i] > 0:
                    group.append(i)
                    counts[i] -= 1
            # Apply the discount for the current group
            total_cost += len(group) * book_price * (1 - discounts[len(group)])
        return total_cost

    total_cost = 0
    while sum(book_counts.values()) > 0:
        # Find the next group of books
        group = [i for i in range(1, 6) if book_counts[i] > 0]
        # Decrease the count of books in the group
        for i in group:
            book_counts[i] -= 1
        # Add the price of the current group to the total cost
        total_cost += len(group) * book_price * (1 - discounts[len(group)])

    return total_cost
