num = int(input("Enter a number: "))

if num < 2:
    print("Not Prime")
else:
    i = 2
    flag = 0
    while i < num:
        if num % i == 0:
            flag = 1
            break
        i += 1

    if flag == 0:
        print("Prime")
    else:
        print("Not Prime")
