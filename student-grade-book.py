# A dictionary is used so each student name can be a unique key.
gradebook = {}
running = True

while running:
    print("=" * 32)
    print("      STUDENT GRADE BOOK")
    print("=" * 32)
    print("1. Add new student")
    print("2. Add student grade")
    print("3. View student record")
    print("4. View all students")
    print("5. Class statistics")
    print("6. Remove student")
    print("7. Exit")
    print("8. Update student grade")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")

        # The in operator prevents duplicate student keys.
        if name in gradebook:
            print(f"Student {name} already exists.")
        else:
            # Each value is a nested dictionary of student information.
            gradebook[name] = {
                "grades": [],
                "average": 0,
                "letter": "N/A"
            }
            print(f"{name} added to the gradebook.")

    elif choice == "2":
        name = input("Enter student name: ")

        if name in gradebook:
            grade = int(input("Enter grade: "))

            if 0 <= grade <= 100:
                gradebook[name]["grades"].append(grade)

                grades = gradebook[name]["grades"]
                average = sum(grades) / len(grades)
                gradebook[name]["average"] = average

                if average >= 90:
                    gradebook[name]["letter"] = "A"
                elif average >= 80:
                    gradebook[name]["letter"] = "B"
                elif average >= 70:
                    gradebook[name]["letter"] = "C"
                elif average >= 60:
                    gradebook[name]["letter"] = "D"
                else:
                    gradebook[name]["letter"] = "F"

                print(f"Grade added for {name}.")
            else:
                print("Grade must be between 0 and 100.")
        else:
            print(f"Student {name} not found.")

    elif choice == "3":
        name = input("Enter student name: ")

        # get() safely returns None when the key is missing.
        student = gradebook.get(name, None)

        if student is None:
            print(f"Student {name} not found.")
        else:
            print("\n--- Student Record ---")
            print(f"Name: {name}")
            print(f"Grades: {student['grades']}")
            print(f"Average: {round(student['average'], 2)}")
            print(f"Letter Grade: {student['letter']}")

    elif choice == "4":
        if len(gradebook) == 0:
            print("The gradebook is empty.")
        else:
            print("\n--- Student Roster ---")

            # keys() gives every student name in the gradebook.
            for name in gradebook.keys():
                print(name)

            print("\n--- All Students ---")
            print(f"Total students: {len(gradebook)}")

            # items() gives each name and nested student record.
            for name, student in gradebook.items():
                print(f"Name: {name}")
                print(f"Grades: {student['grades']}")
                print(f"Average: {round(student['average'], 2)}")
                print(f"Letter Grade: {student['letter']}")

    elif choice == "5":
        if len(gradebook) == 0:
            print("The gradebook is empty.")
        else:
            total_average = 0
            graded_students = 0
            top_name = ""
            top_average = -1

            grade_counts = {
                "A": 0,
                "B": 0,
                "C": 0,
                "D": 0,
                "F": 0
            }

            # values() gives student records for class calculations.
            for student in gradebook.values():
                if len(student["grades"]) > 0:
                    total_average += student["average"]
                    graded_students += 1
                    grade_counts[student["letter"]] += 1

            if graded_students == 0:
                print("No student grades found.")
            else:
                class_average = total_average / graded_students

                for name, student in gradebook.items():
                    if (
                        len(student["grades"]) > 0
                        and student["average"] > top_average
                    ):
                        top_average = student["average"]
                        top_name = name

                print("\n--- Class Statistics ---")
                print(f"Total Students: {len(gradebook)}")
                print(f"Class Average: {round(class_average, 2)}")
                print("\nGrade Distribution:")

                for letter, count in grade_counts.items():
                    print(f"{letter}: {count} student(s)")

                print(
                    f"\nTop Student: {top_name} "
                    f"({round(top_average, 2)} average)"
                )

    elif choice == "6":
        removed_name = input("Enter student to remove: ")

        if removed_name in gradebook:
            # pop() removes the key and returns its student record.
            removed_student = gradebook.pop(removed_name)
            print(f"Removed {removed_name}.")
        else:
            print(f"Student {removed_name} does not exist.")

    elif choice == "7":
        print("Goodbye.")
        running = False

    elif choice == "8":
        name = input("Enter student name: ")
        student = gradebook.get(name, None)

        if student is None:
            print(f"Student {name} not found.")
        elif len(student["grades"]) == 0:
            print(f"Student {name} has no grades to update.")
        else:
            print(f"Current grades: {student['grades']}")
            index = int(input("Enter grade position to update: "))

            if 0 <= index < len(student["grades"]):
                new_grade = int(input("Enter new grade: "))

                if 0 <= new_grade <= 100:
                    student["grades"][index] = new_grade

                    grades = student["grades"]
                    average = sum(grades) / len(grades)
                    student["average"] = average

                    if average >= 90:
                        student["letter"] = "A"
                    elif average >= 80:
                        student["letter"] = "B"
                    elif average >= 70:
                        student["letter"] = "C"
                    elif average >= 60:
                        student["letter"] = "D"
                    else:
                        student["letter"] = "F"

                    print(f"Grade updated for {name}.")
                else:
                    print("Grade must be between 0 and 100.")
            else:
                print("Invalid grade position.")

    else:
        print("Invalid choice.")
