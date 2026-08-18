from itertools import combinations

def total(basket):
    # Define the price per book
    price_per_book = 8
    
    # Function to calculate the minimum price for a given set of books
    def min_price(books):
        if not books:
            return 0
        groups = []
        while books:
            group = set()
            for book in list(books):
                if book not in group:
                    group.add(book)
                    books.remove(book)
                    if len(group) == 5:
                        break
            groups.append(group)
        return sum(len(group) * price_per_book * (1 - 0.9 ** (len(group) - 1)) for group in groups)
    
    # Initialize total cost
    total_cost = 0
    
    # Calculate the total cost by recursively grouping the books
    while basket:
        min_cost = float('inf')
        best_group = None
        for i in range(1, len(basket) + 1):
            for combination in combinations(basket, i):
                remaining_basket = [book for book in basket if book not in combination]
                cost = min_price(combination) + total(remaining_basket)
                if cost < min_cost:
                    min_cost = cost
                    best_group = combination
        basket = [book for book in basket if book not in best_group]
        total_cost += min_cost
    
    return round(total_cost)
