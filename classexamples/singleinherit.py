class parentclass:
    def __init__(self, id, name):
         self.id=id
         self.name=name
    def par_show(self): 
        print(self.id, self.name)
class childclass(parentclass):
    def __init__(self, id, name, age, marks): 
        self.id=id
        self.name=name
        self.age=age 
        self.marks=marks
    def chi_show(self):
        print(self.id, self.name, self.age, self.marks)

x=parentclass(101, "alok") 
x.par_show()
y=childclass(102, "sam",21, 89.91) 
print("inherited attributes from parent class") 
y.par_show()
print("all the members of child along with inherited attributes")
y.chi_show()