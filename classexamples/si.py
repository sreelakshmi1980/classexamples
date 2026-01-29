class Parent:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_parent(self):
        print("Parent Details")
        print("Name:", self.name)
        print("Age:", self.age)


class Child(Parent):
    def __init__(self, name, age, roll_no):
        Parent.__init__(self, name, age)   # parent constructor called
        self.roll_no = roll_no

    def show_child(self):
        print("Child Details")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Roll No:", self.roll_no)


# Parent object
p = Parent("Ravi", 45)
p.show_parent()

print()

# Child object
c = Child("Sree", 20, 101)
c.show_child()
