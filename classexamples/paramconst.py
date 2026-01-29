class student:
     def __init__(self,x,y): 
         self.a = x*x
         self.b = y+y

     def show(self):
        print(self.a, self.b)
s1 = student(5,6)
s1.show()