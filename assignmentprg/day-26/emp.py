import os
from datetime import datetime


class InvalidSalaryError(Exception):
    pass


def total_salary(salaries):
    return sum(salaries)


def highest_salary(salaries):
    return max(salaries)


def lowest_salary(salaries):
    return min(salaries)


def read_salaries(filename):
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Salary file not found: {filename}")

    with open(filename, "r", encoding="utf-8") as file:
        content = file.read().strip()

    if not content:
        return []

    salaries = []
    for token in content.split():
        try:
            salary = int(token)
        except ValueError:
            try:
                salary = float(token)
            except ValueError:
                continue

        if salary < 0:
            raise InvalidSalaryError("Salary cannot be negative")

        if isinstance(salary, float) and salary.is_integer():
            salary = int(salary)

        salaries.append(salary)

    return salaries


def main():
    salary_file = os.path.join(os.getcwd(), "salaries.txt")
    salaries = read_salaries(salary_file)

    if not salaries:
        return

    print(f"Report Generated On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Total Salary: {total_salary(salaries)}")
    print(f"Highest Salary: {highest_salary(salaries)}")
    print(f"Lowest Salary: {lowest_salary(salaries)}")


if __name__ == "__main__":
    main()
