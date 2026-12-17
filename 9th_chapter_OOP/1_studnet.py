# useing own class

class Student:
    def __init__(self, name, house, patronus):
        if not name: 
            raise ValueError("Missing name")

        if house not in ["Gryfindor", "Hufflepuff", "Ravenclaw", "Slytherin", "Thakurgoan"]:
            raise ValueError("Invalid house")
        self.name = name
        self.house = house
        self.patronus = patronus

    def __str__(self):
        return f"{self.name} from {self.house}"

    def charm (self):
        match self.patronus:
            case "Stag": 
                return"🐎"
            case "other":
                return "🛖"
            case "Jack Russel terrier": 
                return"🎉"
            case _:
                return"🪄"


def main():
    student = get_student()
    print("Expecto Patronum")
    print(student.charm())
    #print(f"{student.name} from {student.house}")

def get_student():
    #student  = Student()
    #student.name = input("Name: ")
    #student.house = input("House: ")
    #return student
    name = input("Nmae: ")
    house = input("House: ")
    patronus = input("patronus: ")
    return Student(name, house, patronus)

if __name__ == "__main__":
    main()