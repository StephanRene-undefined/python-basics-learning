# elif used to check multiple conditions
num = int(input("Enter a number: "))
if num > 0:
    print(num, "is a positive number.")
elif num < 0:
    print(num, "is a negative number.")
else:
    print(num, "is zero.")

# student grading system
marks = int(input("Enter your marks: "))
if marks >= 90:
    print("A")
elif marks >= 80:
    print("B")
elif marks >= 70:
    print("C")
elif marks >=60:
    print("D")
elif marks >=50:
    print("E")
else:
    print("F")

    #nested if

username=input("enter username:")
password=input("enter password:")

if username =="admin":
    if password =="1234":
        print("login successful")
    else:
        print("incorrect password")
else:
    print("incorrect username")