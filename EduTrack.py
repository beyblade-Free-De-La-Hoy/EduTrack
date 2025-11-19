class Student:
    def __init__(self, name, age, school_class):
        self.name = name
        self.age = age
        self.school_class = school_class
        self.grades = {}

    def add_grade(self, subject, grade):
        if subject not in self.grades:
            self.grades[subject] = []
        self.grades[subject].append(grade)

    def get_grades(self, subject):
        return self.grades.get(subject, [])


class StudentManager:
    def __init__(self):
        self.students = {}

    def add_student(self):
        name = input("Введіть ім'я учня: ")
        age = input("Введіть вік: ")
        school_class = input("Введіть клас (наприклад 7-Б): ")
        self.students[name] = Student(name, age, school_class)
        print(f"Учня '{name}' додано!\n")

    def list_students(self):
        if not self.students:
            print("Учнів ще немає.\n")
            return
        print("\n=== Список учнів ===")
        for name in self.students:
            print(f"— {name}")
        print()

    def choose_student(self):
        name = input("Введіть ім'я учня: ")
        if name not in self.students:
            print("Учня з таким ім'ям не знайдено!\n")
            return None
        return self.students[name]


class SubjectManager(StudentManager):
    def __init__(self):
        super().__init__()
        self.subjects = ["Англійська", "Математика", "Українська", "Історія", "Інформатика"]

    def choose_subject(self):
        print("\nДоступні предмети:")
        print(", ".join(self.subjects))
        subject = input("Введіть назву предмета: ")
        if subject not in self.subjects:
            print("Такого предмета немає!\n")
            return None
        return subject

    def subject_menu(self, student):
        subject = self.choose_subject()
        if subject is None:
            return
        while True:
            print(f"\nПредмет: {subject}")
            print("1 — переглянути оцінки")
            print("2 — додати оцінку")
            print("3 — назад")
            choice = input("Ваш вибір: ")
            if choice == "1":
                grades = student.get_grades(subject)
                if grades:
                    print(f"Оцінки з {subject}: {grades}\n")
                else:
                    print(f"Оцінок з предмета {subject} ще немає.\n")
            elif choice == "2":
                grade = input("Введіть оцінку: ")
                if grade.isdigit():
                    student.add_grade(subject, int(grade))
                    print("Оцінку додано!\n")
                else:
                    print("Потрібно число!\n")
            elif choice == "3":
                break
            else:
                print("Невірний вибір!\n")


class MenuSystem(SubjectManager):
    def __init__(self):
        super().__init__()

    def main_menu(self):
        while True:
            print("=== ГОЛОВНЕ МЕНЮ ===")
            print("1 — додати учня")
            print("2 — список учнів")
            print("3 — робота з оцінками учня")
            print("4 — вихід")
            choice = input("Ваш вибір: ")
            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.list_students()
            elif choice == "3":
                student = self.choose_student()
                if student:
                    self.subject_menu(student)
            elif choice == "4":
                print("Вихід...")
                break
            else:
                print("Невірний вибір!\n")


if __name__ == "__main__":
    program = MenuSystem()
    program.main_menu()
class SubjectManager(StudentManager):
    def __init__(self):
        super().__init__()
        self.subjects = ["Англійська", "Математика", "Українська", "Історія", "Інформатика"]

    def choose_subject(self):
        print("\nДоступні предмети:")
        print(", ".join(self.subjects))

        subject = input("Введіть назву предмета: ")
        if subject not in self.subjects:
            print("Такого предмета немає!\n")
            return None

        return subject

    def subject_menu(self, student):
        subject = self.choose_subject()
        if subject is None:
            return

        while True:
            print(f"\nПредмет: {subject}")
            print("1 — переглянути оцінки")
            print("2 — додати оцінку")
            print("3 — назад")

            choice = input("Ваш вибір: ")

            if choice == "1":
                grades = student.get_grades(subject)
                if grades:
                    print(f"Оцінки з {subject}: {grades}\n")
                else:
                    print(f"Оцінок з предмета {subject} ще немає.\n")

            elif choice == "2":
                grade = input("Введіть оцінку: ")
                if grade.isdigit():
                    student.add_grade(subject, int(grade))
                    print("Оцінку додано!\n")
                else:
                    print("Потрібно число!\n")

            elif choice == "3":
                break

            else:
                print("Невірний вибір!\n")


class MenuSystem(SubjectManager):
    def __init__(self):
        super().__init__()

    def main_menu(self):
        while True:
            print("=== ГОЛОВНЕ МЕНЮ ===")
            print("1 — додати учня")
            print("2 — список учнів")
            print("3 — робота з оцінками учня")
            print("4 — вихід")

            choice = input("Ваш вибір: ")

            if choice == "1":
                self.add_student()

            elif choice == "2":
                self.list_students()

            elif choice == "3":
                student = self.choose_student()
                if student:
                    self.subject_menu(student)

            elif choice == "4":
                print("Вихід...")
                break

            else:
                print("Невірний вибір!\n")


if __name__ == "__main__":
    program = MenuSystem()
    program.main_menu()

