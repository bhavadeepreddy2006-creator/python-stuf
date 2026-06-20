import os
import statistics

class FileNotFoundCustomError(Exception):
    pass


def calculate_average(marks):
    return statistics.mean(marks)


def highest_mark(marks):
    return max(marks)


def lowest_mark(marks):
    return min(marks)


def read_marks_from_file(filepath):
    if not os.path.exists(filepath):
        raise FileNotFoundCustomError(f"File not found: {filepath}")
    with open(filepath, "r") as file:
        content = file.read().strip()
    if not content:
        return []
    marks = [int(value) for value in content.split()]
    return marks


def main():
    filepath = input().strip()
    marks = read_marks_from_file(filepath)
    if not marks:
        return
    print(f"Average: {calculate_average(marks)}")
    print(f"Highest: {highest_mark(marks)}")
    print(f"Lowest: {lowest_mark(marks)}")


if __name__ == "__main__":
    main()
