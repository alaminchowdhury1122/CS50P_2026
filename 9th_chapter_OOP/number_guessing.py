import random


class Number:
    number =random.randint (1, 100)

    @classmethod
    def sort(cls, number):
        print("Your lyckey number is", number)


Number.sort()