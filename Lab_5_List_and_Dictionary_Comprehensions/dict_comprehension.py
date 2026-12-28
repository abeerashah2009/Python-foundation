"""Dictionary comprehension demonstrations."""

def basic_dictionary_creation():
    students = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
    grades = [85, 92, 78, 96, 88]
    student_grades = {name: grade for name, grade in zip(students, grades)}

    products = ["Laptop", "Mouse", "Keyboard", "Monitor"]
    prices = [999.99, 25.50, 75.00, 299.99]
    product_catalog = {name: price for name, price in zip(products, prices)}

    print("Student grades:", student_grades)
    print("Product catalog:", product_catalog)
    return student_grades, product_catalog


def conditional_dictionary_creation():
    cities = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]
    populations = [8419000, 3980000, 2716000, 2320000, 1680000]

    major_cities = {
        city: population
        for city, population in zip(cities, populations)
        if population > 3000000
    }
    categories = {
        city: "Mega City" if population > 5000000 else "Large City"
        for city, population in zip(cities, populations)
    }

    print("Major cities:", major_cities)
    print("City categories:", categories)
    return major_cities, categories


def advanced_dictionary_techniques():
    fruits = ["apple", "banana", "cherry", "date"]
    fruit_index = {fruit: index for index, fruit in enumerate(fruits)}

    words = ["hello", "python", "dictionary"]
    word_info = {
        word: {
            "length": len(word),
            "uppercase": word.upper(),
            "vowel_count": sum(1 for char in word if char in "aeiou")
        }
        for word in words
    }

    subjects = ["Math", "Science", "English"]
    students = ["Alice", "Bob"]
    grade_book = {
        student: {subject: 80 + index * 5 for index, subject in enumerate(subjects)}
        for student in students
    }

    print("Fruit indexes:", fruit_index)
    print("Word information:", word_info)
    print("Grade book:", grade_book)
    return fruit_index, word_info, grade_book


def interactive_dictionary_builder():
    keys = [x.strip() for x in input("Enter keys separated by commas: ").split(",")]
    values = [x.strip() for x in input("Enter values separated by commas: ").split(",")]

    if len(keys) != len(values):
        print("Error: key and value counts do not match.")
        return {}

    result = {key: value for key, value in zip(keys, values)}
    print("Dictionary:", result)
    return result


if __name__ == "__main__":
    basic_dictionary_creation()
    conditional_dictionary_creation()
    advanced_dictionary_techniques()
    interactive_dictionary_builder()
