"""Real-world sales analysis using list and dictionary comprehensions."""

def data_analysis_scenario():
    sales = [
        {"product": "Laptop", "price": 999.99, "quantity": 5, "month": "January", "salesperson": "Alice"},
        {"product": "Mouse", "price": 25.50, "quantity": 20, "month": "January", "salesperson": "Bob"},
        {"product": "Keyboard", "price": 75.00, "quantity": 15, "month": "February", "salesperson": "Alice"},
        {"product": "Monitor", "price": 299.99, "quantity": 8, "month": "February", "salesperson": "Charlie"},
        {"product": "Headphones", "price": 150.00, "quantity": 12, "month": "March", "salesperson": "Bob"},
        {"product": "Laptop", "price": 999.99, "quantity": 3, "month": "March", "salesperson": "Alice"},
        {"product": "Tablet", "price": 399.99, "quantity": 6, "month": "March", "salesperson": "Charlie"},
    ]

    high_value_sales = [
        {"product": item["product"],
         "total": item["price"] * item["quantity"],
         "salesperson": item["salesperson"]}
        for item in sales if item["price"] * item["quantity"] > 1000
    ]

    salespeople = {item["salesperson"] for item in sales}
    performance = {
        person: {
            "total_sales": sum(item["price"] * item["quantity"]
                               for item in sales if item["salesperson"] == person),
            "items_sold": sum(item["quantity"] for item in sales
                              if item["salesperson"] == person),
            "transactions": sum(1 for item in sales
                                if item["salesperson"] == person),
        }
        for person in salespeople
    }

    monthly_sales = {
        month: sum(item["price"] * item["quantity"]
                   for item in sales if item["month"] == month)
        for month in {item["month"] for item in sales}
    }

    print("High-value sales:", high_value_sales)
    print("Salesperson performance:", performance)
    print("Monthly sales:", monthly_sales)
    return high_value_sales, performance, monthly_sales


if __name__ == "__main__":
    data_analysis_scenario()
