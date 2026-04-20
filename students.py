class Student:
    def __init__(self, id: int, name: str, grade: int):
        self.id = id
        self.name = name
        self.grade = grade

    def __repr__(self):
        return f'ID: {self.id} | Имя: {self.name} | Оценка: {self.grade}'


class StudentManager:
    def __init__(self):
        self.students = []
        self.id = 0

    def add_student(self):
        print('--------------------------------------------')
        self.id += 1
        student_id = self.id
        name = input("Введи имя: ")
        grade = int(input("Введи оценку: "))
        self.students.append(Student(student_id, name, grade))
        print("Студент добавлен")

    def view(self):
        print('--------------------------------------------')
        if len(self.students) != 0:
            for s in self.students:
                print(s)
        else:
            print("Студентов нет")

    def update_grade(self):
        print('--------------------------------------------')
        student_id = int(input('Введи id: '))
        if not any(s.id == student_id for s in self.students):
            print("Студент не найден")
        else:
            for i in self.students:
                if i.id == student_id:
                    print(f'{i.name} | {i.grade}')
                    i.grade = int(input('Введи новую оценку: '))
                    print('Оценка обновлена')
                    break

    def delete_student(self):
        print('--------------------------------------------')
        student_id = int(input('Введи id: '))
        if not any(s.id == student_id for s in self.students):
            print("Студент не найден")
        else:
            for i in self.students:
                if i.id == student_id:
                    print(f'id: {i.id} | name: {i.name}')
                    print('Удалить  |  отмена')
                    print('   1     |    0')
                    decide = int(input())
                    if decide == 1:
                        self.students.remove(i)
                        print("Студент удален")
                        for s in self.students:
                            if student_id < s.id:
                                s.id -= 1
                        self.id -= 1
                        break
                    if decide == 0:
                        break


def menu():
    print('1. Добавить студента')
    print("2. Список студентов")
    print("3. Обновить оценку")
    print("4. Удалить студента")
    print("5. Выход")


def main():
    manager = StudentManager()
    while True:
        menu()
        n = int(input('Выбери действие: '))
        match n:
            case 1:
                manager.add_student()
            case 2:
                manager.view()
            case 3:
                manager.update_grade()
            case 4:
                manager.delete_student()
            case 5:
                break
            case _:
                print("Неверный выбор")


main()