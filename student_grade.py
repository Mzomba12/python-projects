def add_student(students):
    name = input("Enter student name: ")
    mark = float(input("Enter student mark: "))
    students[name] = mark
    print(f"{name} added successfully.\n")


def view_students(students):
    if not students:
        print("No students found.\n")
        return

    print("\nStudent Records")
    print("-" * 20)
    for name, mark in students.items():
        print(f"{name}: {mark}")
    print()


def calculate_average(students):
    if not students:
        print("No students available.\n")
        return

    average = sum(students.values()) / len(students)
    print(f"Average Mark: {average:.2f}\n")


def highest_student(students):
    if not students:
        print("No students available.\n")
        return

    name = max(students, key=students.get)
    print(f"Top Student: {name} ({students[name]})\n")


def main():
    students = {}

    while True:
        print("===== STUDENT GRADE MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Calculate Average")
        print("4. Highest Mark")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            calculate_average(students)

        elif choice == "4":
            highest_student(students)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()
