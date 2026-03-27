# Simple CRUD Console Application in Python

students = []

def create_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = input("Enter Student Age: ")
    course = input("Enter Course Name: ")

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)
    print("Student added successfully.\n")


def read_students():
    if not students:
        print("No student records found.\n")
        return

    print("\nStudent Records:")
    for student in students:
        print(f"ID: {student['id']}, Name: {student['name']}, Age: {student['age']}, Course: {student['course']}")
    print()


def update_student():
    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:
            print("Record found. Enter new details:")
            student["name"] = input("Enter New Name: ")
            student["age"] = input("Enter New Age: ")
            student["course"] = input("Enter New Course: ")
            print("Student record updated successfully.\n")
            return

    print("Student ID not found.\n")


def delete_student():
    student_id = input("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print("Student record deleted successfully.\n")
            return

    print("Student ID not found.\n")


def menu():
    while True:
        print("===== Student Record Management System =====")
        print("1. Create Student Record")
        print("2. Read Student Records")
        print("3. Update Student Record")
        print("4. Delete Student Record")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_student()
        elif choice == "2":
            read_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please try again.\n")


menu()
