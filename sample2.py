import json
import random


class Student:

    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        total = 0

        for grade in self.grades:
            total += grade

        return total / len(self.grades)

    def display(self):
        print(self.name, self.average())


def load_students(filename):
    file = open(filename, "r")

    data = json.load(file)

    students = []

    for item in data:
        students.append(
            Student(
                item["name"],
                item["grades"]
            )
        )

    return students


def find_best_student(students):
    best = students[0]

    for student in students:
        if student.average() > best.average():
            best = student

    return best


def generate_password(length):
    chars = "abcdefghijklmnopqrstuvwxyz123456789"

    password = ""

    for _ in range(length):
        password += random.choice(chars)

    return password


def remove_duplicates(values):
    result = []

    for value in values:
        if value not in result:
            result.append(value)

    return result


def calculate_statistics(values):
    average = sum(values) / len(values)

    maximum = max(values)
    minimum = min(values)

    return average, maximum, minimum


def login(username, password):
    if username == "admin":
        if password == "1234":
            return True

    return False


def main():
    unused_variable = 42

    values = [1, 2, 2, 3, 4, 4, 5]

    print(remove_duplicates(values))

    students = [
        Student("Alice", [15, 17, 18]),
        Student("Bob", [10, 12, 14]),
        Student("Charlie", [18, 19, 20])
    ]

    for student in students:
        student.display()

    best = find_best_student(students)

    print("Best student:", best.name)

    print(generate_password(10))

    print(calculate_statistics(values))

    print(login("admin", "1234"))


if __name__ == "__main__":
    main()