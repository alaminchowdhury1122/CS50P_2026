#import random
#
#class Hat:
#    def __init__(self):
#        self.houses = ["Gryfindor", "Hufflepunff", "Ravenclaw", "slytherin"]
#
#    def sort(self, name):
#        print(name, "is in", random.choice(self.houses))
#
#
#hat  = Hat()
#hat.sort("Harry")


import random

class Hat: 
    house = ["Gryfindor", "Hufflepnuff" , "Revenclaw", "Thakurgoan"]

    @classmethod

    def sort(cls, name):
        print(name, "is in", random.choice(cls.house))


Hat.sort("Al Amin Chowdhury")