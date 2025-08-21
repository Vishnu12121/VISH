# Sample product data
products = [
    {"name": "Laptop", "category": "Electronics", "price": 800},
    {"name": "Headphones", "category": "Electronics", "price": 50},
    {"name": "Coffee Maker", "category": "Home Appliances", "price": 100},
    {"name": "Desk Chair", "category": "Furniture", "price": 150},
    {"name": "Smartphone", "category": "Electronics", "price": 600},
]

def recommend_products(user_interest, budget):
    recommendations = []
    for product in products:
        # Recommend if category matches and price is within budget
        if product["category"] == user_interest and product["price"] <= budget:
            reason = (
                f"We recommend the {product['name']} because it matches your interest in "
                f"{user_interest} and fits your budget of ${budget}."
            )
            recommendations.append((product["name"], reason))
    return recommendations

# Example usage
interest = input("What category are you interested in? (Electronics, Home Appliances, Furniture): ")
budget = int(input("What is your budget? "))

results = recommend_products(interest, budget)
if results:
    for name, reason in results:
        print(f"Suggestion: {name}\nReason: {reason}\n")
else:
    print("No products match your criteria.")
