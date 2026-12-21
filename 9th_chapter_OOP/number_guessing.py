import random


class Number:
    number = (1,2,3,4,5,6,7,8,9,10)

    @classmethod
    def sort(cls, number):
        print("Your lyckey number is", random.choice(cls.number))


Number.sort("Lucley")