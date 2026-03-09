"""Test file for ruff linting."""


def calculate_sum(numbers: list[int]) -> int:
    """Calculate sum of numbers."""
    total = 0
    for num in numbers:
        total += num
    return total


def main():
    """Main function."""
    numbers = [1, 2, 3, 4, 5]
    result = calculate_sum(numbers)
    print(f"The sum is: {result}")


if __name__ == "__main__":
    main()