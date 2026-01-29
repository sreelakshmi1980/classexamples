class parentclass:
    def par_show(self):
        print(self.id, self.name)

class childclass(parentclass):
    def chi_show(self):
        print(self.id, self.name, self.age, self.marks)

# object of parent class
x = parentclass()
x.id = 101
x.name = "alok"
x.par_show()

# object of child class
y = childclass()
y.id = 102
y.name = "sam"
y.age = 21
y.marks = 89.91

print("inherited attributes from parent class")
y.par_show()

print("all the members of child along with inherited attributes")
y.chi_show()
