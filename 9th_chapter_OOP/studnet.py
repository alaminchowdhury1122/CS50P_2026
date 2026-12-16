# useing own class

class Student:
    def __init__(self, name, house):
        self.name = name
        self.house = house


def main():
    student = get_student()
    print(f"{student.name} from {student.house}")

def get_student():
    #student  = Student()
    #student.name = input("Name: ")
    #student.house = input("House: ")
    #return student
    name = input("Nmae: ")
    house = input("House: ")
    student = Student(name, house)
    return student


if __name__ == "__main__":
    main()