
# Student Management System

students = []

def add_student():
    name = input("Enter student name: ")
    roll = int(input("Enter roll number: "))
    
    marks = []
    for i in range(3):
        mark = float(input(f"Enter subject {i+1} marks: "))
        marks.append(mark)

    total = sum(marks)
    average = total / 3

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 50:
        grade = "C"
    else:
        grade = "Fail"

    student = {
        "name": name,
        "roll": roll,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": grade
    }

    students.append(student)
    print("\nStudent added successfully!")

def display_students():
    if not students:
        print("No student records found.")
        return

    print("\n----- Student Records -----")
    for student in students:
        print("Name:", student["name"])
        print("Roll Number:", student["roll"])
        print("Marks:", student["marks"])
        print("Total:", student["total"])
        print("Average:", round(student["average"], 2))
        print("Grade:", student["grade"])
        print("---------------------------")

def main():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            print("Thank you!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
