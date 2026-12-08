from datetime import datetime
import json
import os

DATA_FILE = "attendance_records.json"


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def add_student(data):
    roll = input("Enter Roll Number: ").strip()
    if roll in data:
        print("Student with this Roll Number already exists.")
        return
    name = input("Enter Student Name: ").strip()
    data[roll] = {"name": name, "attendance": {}}
    save_data(data)
    print(f"Student '{name}' (Roll: {roll}) added.")


def mark_attendance(data):
    if not data:
        print("No students found. Add students first.")
        return

    date_str = input(
        "Enter Date (YYYY-MM-DD) or press Enter for today: "
    ).strip()
    if not date_str:
        date_str = datetime.now().strftime("%Y-%m-%d")

    print(f"\nMarking attendance for {date_str} (P = Present, A = Absent):")
    for roll, info in data.items():
        while True:
            status = (
                input(f"Roll {roll} - {info['name']} (P/A): ").strip().upper()
            )
            if status in ("P", "A"):
                info["attendance"][date_str] = status
                break
            print("Invalid input. Enter P or A.")

    save_data(data)
    print("Attendance saved!")


def view_report(data):
    if not data:
        print("No records found.")
        return

    print("\n--- Student Attendance Report ---")
    for roll, info in data.items():
        records = info["attendance"]
        total_days = len(records)
        present_days = sum(1 for status in records.values() if status == "P")
        percentage = (present_days / total_days * 100) if total_days > 0 else 0.0

        print(
            f"Roll: {roll} | Name: {info['name']} | "
            f"Present: {present_days}/{total_days} | "
            f"Attendance: {percentage:.1f}%"
        )
    print("---------------------------------\n")


def main():
    data = load_data()
    while True:
        print("1. Add Student")
        print("2. Mark Attendance")
        print("3. View Attendance Report")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student(data)
        elif choice == "2":
            mark_attendance(data)
        elif choice == "3":
            view_report(data)
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid option. Try again.\n")


if __name__ == "__main__":
    main()

