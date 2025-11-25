from calculation import calculate_total, calculate_percentage, calculate_grade
from storage import add_student_record, get_all_students
from tabulate import tabulate
from utilities.helpers import clear_screen, line

def enter_student():
    name = input("Enter Name: ")
    roll = input("Enter Roll No: ")

    print("Enter marks for 5 subjects:")
    marks = []
    for i in range(1, 6):
        m = int(input(f"Subject {i}: "))
        marks.append(m)

    total = calculate_total(marks)
    percent = calculate_percentage(total, 5)
    grade = calculate_grade(percent)

    record = {
        "Name": name,
        "Roll": roll,
        "Marks": tuple(marks),
        "Total": total,
        "Percentage": percent,
        "Grade": grade
    }

    add_student_record(record)
    print("\nRecord Added Successfully!")


def show_students():
    data = get_all_students()
    
    if not data:
        print("No records found!")
        return

    rows = []
    for s in data:
        rows.append([
            s["Name"],
            s["Roll"],
            s["Total"],
            round(s["Percentage"], 2),
            s["Grade"]
        ])

    print(tabulate(rows, headers=["Name", "Roll", "Total", "Percentage", "Grade"]))
    

def main():
    while True:
        clear_screen()
        line()
        print(" STUDENT REPORT CARD SYSTEM ")
        line()
        print("1. Add Student")
        print("2. View All Students")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            enter_student()
            input("\nPress Enter to continue...")
        elif choice == "2":
            show_students()
            input("\nPress Enter to continue...")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid input!")
            input("Press Enter to continue...")


if __name__ == "__main__":
    main()
