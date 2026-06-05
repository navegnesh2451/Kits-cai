#1
for i in range(1, 6):
    print("Hello World")

    

#2
n = int(input("Enter a number: "))
for i in range(n,0, -1):
    print(i)



#3
i = int(input("Enter a number: "))
for i in range(0, i+1, 2):
    print(i)



#4
i = int(input("Enter a number: "))
for i in range(1, i+3, 2):
    print(i)



#5
i = int(input("Enter a number: "))
fact = 1
for i in range(1, i+1):
    fact = fact*i
print("Factorial of", i, "is", fact)



#6
num = int(input("Enter a number: "))
j=1
print("Multiplication table of", num)
for i in range(num, num+1):
    print(num, "x", i, "=", num*i)
    for j in range(num, j+1):
        print(num, "x", j, "=", num*j)



#7       
n = input("Enter number: ")

if n == n[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")



#8
def add(y):
    x = 10
    c = x+y
    return c
sum = add(20)
print(sum)



#9
while True:
    choise = int(input("Enter your choice: "))
    if choise == 6:
        break
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    if choise == 1:
        print("Sum is", a+b)
    elif choise == 2:
        print("Difference is", a-b)
    elif choise == 3:
        print("Product is", a*b)
    elif choise == 4:
        print("Quotient is", a/b)
    elif choise == 5:
        print("Remainder is", a%b)
    else:
        print("Invalid choice")



#10
area = lambda r:3.14*r**2
print("Area of circle is", area(5))

square = lambda l: l*l
print("Area of square is", square(5))


#11
def show(*n):
    print(sum(n))
show(1,2,3,4,5,6,7,8,9,10)


#12
a = ['one', 'two', 'three', 'four']
print('Acessing straight:')
print(a[0])
print(a[1])
print(a[2])
print(a[3])
print('Acessing Reverse:')
print(a[-1])
print(a[-2])
print(a[-3])
print(a[0])


#13
a = ['one', 'two', 'three', 'four']
for i in range(len(a)):
    print(f"Index {i}: {a[i]}")


#14
a = ['one', 'two', 'three', 'four']
print(a[:])
print(a[1:])
print(a[:1])
print(a[:2])


#15
a = ['one', 'two', 'three', 'four']
a.insert(4, 'five')
print(a)
a.pop(4)
print(a)
print(a.index('two' ))


#16
size =(int(input("Enter the size of the list: ")))
Age =[]
for i in ele(size):
    list.append(int(input("Enter element: ")))
print("The list is: ", Age)
for i in Age:
    if Age <= 12:
        print(f"{Age}-------------10$")
    elif Age > 12 and Age <= 60:
        print(f"{Age}-------------15$")
    elif Age > 60:
        print(f"{Age}-------------20$")
    else:
        ("Enter a valid number")
print(Age)



                  








  