class Person:
    def __init__(self, n, a):
     self.name = n 
     self.age = a
    def display(self):
        print("Hello my name is " + self.name)

p1 = Person("sree", 12)
p1.display()