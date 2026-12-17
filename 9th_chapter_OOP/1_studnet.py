# useing own class

class Student:
    def __init__(self, name, house, patronus):
        if not name: 
            raise ValueError("Missing name")

        if house not in ["Gryfindor", "Hufflepuff", "Ravenclaw", "Slytherin", "Thakurgoan"]:
            raise ValueError("Invalid house")
        self.name = name
        self.house = house

    def __str__(self):
        return f"{self.name} from {self.house}"


def main():
    student = get_student()
    print(student)
    #print(f"{student.name} from {student.house}")

def get_student():
    #student  = Student()
    #student.name = input("Name: ")
    #student.house = input("House: ")
    #return student
    name = input("Nmae: ")
    house = input("House: ")
    return Student(name, house)

if __name__ == "__main__":
    main()