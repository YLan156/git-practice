"""A tiny data analysis script for Git practice."""

def mean(numbers):
    return sum(numbers) / len(numbers)


def median(numbers):
    nums = sorted(numbers)
    return nums[len(nums)//2]


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5]
    print(f"mean = {mean(data)}")
    print(f"median = {median(data)}")
#网页端测试

def std(numbers):
    m = mean(numbers)
    variance = sum((x - m) ** 2 for x in numbers) / len(numbers)
    return variance ** 0.5
