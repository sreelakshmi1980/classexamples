class student:
    def  __init__(self,name,age):
     self.name=name 
     self.age=age
    def display(self):
     print(self.name,self.age)
list1=[]
for i in range(1,5):
  n=input("enter name") 
  a=int(input("enter age"))
  obj=student(n,a) 
  list1.append(obj)

for obj in list1:
  obj.display()