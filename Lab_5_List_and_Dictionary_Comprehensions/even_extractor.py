"""Extract even numbers using list comprehensions."""

def demonstrate_even_extraction():
    numbers = list(range(1, 101))
    small = list(range(1, 11))
    mixed = [15, 22, 33, 44, 55, 66, 77, 88, 99, 100]

    even_basic = [n for n in small if n % 2 == 0]
    even_range = [n for n in range(1, 21) if n % 2 == 0]
    even_squared = [n ** 2 for n in small if n % 2 == 0]
    even_greater_five = [n for n in numbers if n % 2 == 0 and n > 5]
    even_formatted = [f"Number {n} is even" for n in mixed if n % 2 == 0]

    print("Basic even numbers:", even_basic)
    print("Even numbers 1-20:", even_range)
    print("Even squares:", even_squared)
    print("Even numbers greater than 5:", even_greater_five[:10])
    print("Formatted:", even_formatted)
    return even_basic, even_range, even_squared


def interactive_even_finder():
    try:
        numbers = [int(x) for x in input("Enter integers separated by spaces: ").split()]
        evens = [n for n in numbers if n % 2 == 0]
        print("Even numbers:", evens)
        print("Count:", len(evens))
        if numbers:
            print(f"Percentage: {len(evens) / len(numbers) * 100:.1f}%")
    except ValueError:
        print("Error: enter valid integers.")


if __name__ == "__main__":
    demonstrate_even_extraction()
    interactive_even_finder()
