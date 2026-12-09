
student_records = []

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add student")
    print("2. Update student")
    print("3. Delete student")
    print("4. View all students")
    print("5. Search student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        student_id = input("Enter student ID: ")
        name = input("Enter student name: ")
        age = input("Enter student age: ")
        gender = input("Enter student gender: ")
        course = input("Enter student course: ")
        year = input("Enter year of study: ")

        student = {
            "ID": student_id,
            "Name": name,
            "Age": age,
            "Gender": gender,
            "Course": course,
            "Year": year
        }

        student_records.append(student)
        print("Student added successfully.")

    elif choice == "2":
        student_id = input("Enter student ID to update: ")

        for student in student_records:
            if student["ID"] == student_id:
                student["Name"] = input("Enter new name: ")
                student["Age"] = input("Enter new age: ")
                student["Gender"] = input("Enter new gender: ")
                student["Course"] = input("Enter new course: ")
                student["Year"] = input("Enter new year: ")

                print("Student updated successfully.")
                break
        else:
            print("Student not found.")

    elif choice == "3":
        student_id = input("Enter student ID to delete: ")

        for student in student_records:
            if student["ID"] == student_id:
                student_records.remove(student)
                print("Student deleted successfully.")
                break
        else:
            print("Student not found.")

    elif choice == "4":
        if len(student_records) == 0:
            print("No student records found.")
        else:
            for student in student_records:
                print("\n", student)

    elif choice == "5":
        search = input("Enter student ID or name: ")

        found = False

        for student in student_records:
            if student["ID"] == search or student["Name"].lower() == search.lower():
                print("\nStudent found:")
                print(student)
                found = True

        if not found:
            print("Student not found.")

    elif choice == "6":
        print("Thank you for using the Student Management System.")
        break

    else:
        print("Invalid choice. Please try again.")
