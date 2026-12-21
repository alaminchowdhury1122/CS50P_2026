import random


class Number:
    def __init__(self):
        self.number = (1,2,3,4,5,6,7,8,9,10)

    def sort(self, number):
        print("The number is", random.choice(self.number))


number = Number()
number.sort("Your luckey number is ")