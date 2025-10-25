import json
import uuid


class Student:
    def __init__(self, name):
        self.id = str(uuid.uuid4())[:8]
        self.name = name
        self.subjects = {}

    def add_subject(self, subject, score):
        if not (0 <= score <= 100):
            raise ValueError("Score must be between 0 and 100.")
        self.subjects[subject] = score

    def calculate_average(self):
        if not self.subjects:
            return 0
        return sum(self.subjects.values()) / len(self.subjects)

    def get_grade(self):
        avg = self.calculate_average()
        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 60:
            return "C"
        else:
            return "Fail"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "subjects": self.subjects,
        }

    @classmethod
    def from_dict(cls, data):
        s = cls(data["name"])
        s.id = data["id"]
        s.subjects = data["subjects"]
        return s


class GradeManager:
    def __init__(self):
        self.students = []

    def add_student(self, name, subjects):
        student = Student(name)
        for sub, mark in subjects.items():
            student.add_subject(sub, mark)
        self.students.append(student)
        print(f"\n✅ Student '{name}' added successfully! (ID: {student.id})")

    def find_student(self, student_id):
        for s in self.students:
            if s.id == student_id:
                return s
        return None

    def update_scores(self, student_id, subject, score):
        student = self.find_student(student_id)
        if not student:
            print("❌ Student not found.")
            return
        student.add_subject(subject, score)
        print(f"✅ Updated {subject} for {student.name}.")

    def view_report(self, student_id):
        s = self.find_student(student_id)
        if not s:
            print("❌ Student not found.")
            return

        print("\n" + "=" * 40)
        print(f"Report Card for: {s.name} (ID: {s.id})")
        print("=" * 40)
        if not s.subjects:
            print("No subjects found.")
        else:
            for sub, mark in s.subjects.items():
                print(f"{sub:<15}: {mark:>3}")
        print("-" * 40)
        print(f"Average: {s.calculate_average():.2f}")
        print(f"Grade: {s.get_grade()}")
        print("=" * 40 + "\n")

    def delete_student(self, student_id):
        student = self.find_student(student_id)
        if not student:
            print("❌ Student not found.")
            return
        self.students.remove(student)
        print(f"🗑️  Deleted record for {student.name}.")

    def save_to_file(self, filename="grades.json"):
        with open(filename, "w") as f:
            json.dump([s.to_dict() for s in self.students], f, indent=4)
        print("💾 Data saved successfully to grades.json")

    def load_from_file(self, filename="grades.json"):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
                self.students = [Student.from_dict(d) for d in data]
            print("📂 Data loaded successfully.")
        except FileNotFoundError:
            print("⚠️  No saved data found. Starting fresh.")


def main():
    gm = GradeManager()
    gm.load_from_file()

    while True:
        print("\n===== STUDENT REPORT CARD MANAGER =====")
        print("1. Add Student")
        print("2. Update Scores")
        print("3. View Report")
        print("4. Delete Student")
        print("5. Save & Exit")
        print("=======================================")
        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip()
            subjects = {}
            while True:
                sub = input("Enter subject (or 'done' to finish): ").strip()
                if sub.lower() == "done":
                    break
                try:
                    score = int(input(f"Enter marks for {sub}: "))
                    subjects[sub] = score
                except ValueError:
                    print("⚠️  Please enter a valid number.")
            gm.add_student(name, subjects)

        elif choice == "2":
            sid = input("Enter Student ID: ").strip()
            sub = input("Enter subject to update/add: ").strip()
            try:
                score = int(input("Enter new score: "))
                gm.update_scores(sid, sub, score)
            except ValueError:
                print("⚠️  Invalid score entered.")

        elif choice == "3":
            sid = input("Enter Student ID: ").strip()
            gm.view_report(sid)

        elif choice == "4":
            sid = input("Enter Student ID to delete: ").strip()
            gm.delete_student(sid)

        elif choice == "5":
            gm.save_to_file()
            print("👋 Exiting program...")
            break

        else:
            print("⚠️  Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
