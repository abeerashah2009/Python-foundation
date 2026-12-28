"""Conditional list and dictionary comprehension patterns."""

def filtering_comprehensions():
    students = [
        {"name": "Alice", "age": 20, "grade": 85, "major": "Computer Science"},
        {"name": "Bob", "age": 22, "grade": 92, "major": "Mathematics"},
        {"name": "Charlie", "age": 19, "grade": 78, "major": "Physics"},
        {"name": "Diana", "age": 21, "grade": 96, "major": "Computer Science"},
        {"name": "Eve", "age": 20, "grade": 88, "major": "Chemistry"},
    ]

    high_achievers = [s["name"] for s in students if s["grade"] >= 85]
    cs_students = [
        s["name"] for s in students
        if s["major"] == "Computer Science" and s["grade"] >= 85
    ]
    special_students = [
        s["name"] for s in students if s["age"] < 20 or s["grade"] >= 90
    ]
    print("High achievers:", high_achievers)
    print("Computer Science achievers:", cs_students)
    print("Special students:", special_students)
    return high_achievers, cs_students, special_students


def conditional_expressions():
    temperatures = [32, 68, 85, 100, 212, 0, -10, 45, 75, 90]
    descriptions = [
        f"{temp} F - {'Hot' if temp > 80 else 'Cool'}"
        for temp in temperatures
    ]
    categories = {
        temp: "Freezing" if temp <= 32 else
        "Cold" if temp < 50 else
        "Warm" if temp < 80 else "Hot"
        for temp in temperatures
    }
    status = {temp: "Safe" if 32 < temp < 100 else "Extreme"
              for temp in temperatures}

    print("Descriptions:", descriptions)
    print("Categories:", categories)
    print("Temperature status:", status)
    return descriptions, categories, status


def advanced_conditional_patterns():
    inventory = [
        {"name": "Laptop", "price": 999.99, "stock": 5, "category": "Electronics"},
        {"name": "Book", "price": 15.99, "stock": 50, "category": "Education"},
        {"name": "Headphones", "price": 199.99, "stock": 0, "category": "Electronics"},
        {"name": "Chair", "price": 299.99, "stock": 8, "category": "Furniture"},
        {"name": "Monitor", "price": 399.99, "stock": 3, "category": "Electronics"},
    ]

    available = [
        item["name"] for item in inventory
        if item["category"] == "Electronics"
        and item["stock"] > 0 and item["price"] < 500
    ]

    status = {
        item["name"]: (
            "RESTOCK" if item["stock"] == 0 else
            "LOW STOCK" if item["stock"] < 5 else "OK"
        )
        for item in inventory
    }

    categories = {item["category"] for item in inventory}
    category_items = {
        category: [item["name"] for item in inventory
                   if item["category"] == category and item["stock"] > 0]
        for category in categories
    }

    print("Available electronics:", available)
    print("Inventory status:", status)
    print("Category items:", category_items)
    return available, status, category_items


def interactive_conditional_comprehension():
    try:
        choice = input("1 Even, 2 Divisible, 3 Classify, 4 Range: ").strip()
        numbers = range(1, 101)

        if choice == "1":
            result = [n for n in numbers if n % 2 == 0]
        elif choice == "2":
            divisor = int(input("Enter divisor: "))
            if divisor == 0:
                raise ValueError("Divisor cannot be zero")
            result = [n for n in numbers if n % divisor == 0]
        elif choice == "3":
            result = [f"{n} is {'even' if n % 2 == 0 else 'odd'}"
                      for n in range(1, 21)]
        elif choice == "4":
            low = int(input("Minimum: "))
            high = int(input("Maximum: "))
            kind = input("even/odd/all: ").strip().lower()
            result = [
                n for n in numbers if low <= n <= high
                and (kind == "all" or (kind == "even" and n % 2 == 0)
                     or (kind == "odd" and n % 2 != 0))
            ]
        else:
            print("Invalid choice.")
            return []

        print("Result:", result)
        return result
    except ValueError as error:
        print("Invalid input:", error)
        return []


if __name__ == "__main__":
    filtering_comprehensions()
    conditional_expressions()
    advanced_conditional_patterns()
    interactive_conditional_comprehension()
