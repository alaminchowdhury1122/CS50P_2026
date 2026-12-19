# useing property in class

class student: 
    def __init__(self, name, house):
        if not name : 
            raise ValueError("Missing name")

        if not house in ["Gryfindor", "Hufflepuff", "Ravenclaw", "Slytherin", "Thakurgoan"]:
            raise ValueError ("Missing house")
            

        self.name= name
        self.house = house 


    def __str__(self):
     return f"{self.name} from {self.house}"
    
    @property
    def house(self):
        return self.house

    @house.setter
    def house(self, house):
        if house not in ["Gryfindor", "Hufflepuff", "Ravenclaw", "Slytherin", "Thakurgoan"]:
            raise ValueError ("Missing house")
        self.house = house


def main():
    student = get_student()
    print(student)

def get_student():
    name = input("Name: ")
    house = input ("House: ")
    return student (name, house)


if __name__ == "__main__":
    main()