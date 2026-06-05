#1
a = int(input("Enter a value"))
if a%2 == 0:
    print("It is an even number")
elif a ==0:
    print("It is zero")
else:
    print("It is an odd number")

#2
age = int (input("what is your age"))
res = "Eligible" if age >= 18 else "Not Eligible"
print("you are", res, "to vote")

#3
month = int(input("Enter month number"))
if month >= 1 and month <=12:
    print("Month is a valid")   
else:
    print("RE check month")

#4
year = int(input("Enter year"))
if (year%4 == 0 and year%100 != 0) or (year%400 == 0):
    print(year, "is a leap year")
