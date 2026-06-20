class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def is_pass(self):
        return self.marks >= 40

try:
    passed_count = 0

    with open("students.txt", "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            try:
                name, marks = line.split(",")
                marks = int(marks)
                student = Student(name, marks)

                if student.is_pass():
                    passed_count += 1

            except ValueError:
                # Ignore records where marks are not numeric
                continue

    print(passed_count)

except FileNotFoundError:
    print("File Not Found")