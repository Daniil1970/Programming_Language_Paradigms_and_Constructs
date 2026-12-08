def sort_by_abs(numbers):
    return sorted(numbers, key=abs, reverse=True)


if __name__ == "__main__":
    numbers = [4, -30, 30, 100, -100, 123, 1, 0, -1, -4]
    print(sort_by_abs(numbers))
