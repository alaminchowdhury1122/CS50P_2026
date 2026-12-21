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
    def __init__(self):
        self.house = ["Gryfindor", "Hufflepnuff" "Revenclase", "Thakurgoan"]

    def sort(self, name):
        print(name, "is in", random.choice(self.house))


hat = Hat()
hat.sort("Al Amin Chowdhury")