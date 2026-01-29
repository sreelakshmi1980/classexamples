def greet(x):
    print("Good Morning", x)
    return

print(greet("sam"))
def absvalue(num):
	if num>=0:
		return num
	else:
		return (-num)

print(absvalue(-2))

x=20
y=1.23
z=True
def fun(x,y,z):
    x=30
    y=3.45
    z=False
    print(x,y,z)
fun(x,y,z)
print(x,y,z)


'''def add(a,b):
	c=a+b
	return(c)

z=add(10,20)
print(z)'''