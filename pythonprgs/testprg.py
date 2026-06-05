#1
a,b,c = map(int,input("Enter a, b and c values") .split())
if a > b and a > c:
    print("a is greatest")
elif b > a and b > c:
    print("b is greatest")
else:
    print("c is greatest")

#2
a,b,c = map(int,input("Enter a, b and c values") .split())
if a < b and a < c:
    print("a is smallest")
elif b < a and b < c:
    print("b is smallest")
else:
    print("c is smallest")

#3
a,b = map(int,input("Enter a and b values") .split())
if a > b:
    print("a is greater than b")
else:
    print("b is greater than a")

#4
a,b,c = map(int,input("Enter a, b and c values") .split())
if a < b and a > c or a > b and a < c:
    print(f"{a} is the middle number")
elif b < a and b > c or b > a and b < c:
    print(f"{b} is the middle number")
else:   
    print(f"{c}is the middle number")



   
