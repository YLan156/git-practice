"""A tiny data analysis script for Git practice."""


def mean(numbers):
    return sum(numbers) / len(numbers)


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5]
    print(f"mean = {mean(data)}")