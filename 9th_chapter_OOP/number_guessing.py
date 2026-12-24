import random


class Number:
    @classmethod
    def sort (cls):
        number = random.randint(1,100)
        print ("Your luckey number is, ", number)

Number.sort()