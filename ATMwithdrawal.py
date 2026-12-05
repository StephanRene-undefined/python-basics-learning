balance = 10000

money = int(input("Enter the amount to be withdrawn: "))

if money > 0:
    if money % 100 == 0:
        if money <= 9000:
            print("Amount withdrawn:", money)
            balance = balance - money
            print("Remaining balance:", balance)
        else:
            print("Amount not withdrawn as it is above 9000")
    else:
        print("Amount not withdrawn as it is not a multiple of 100")
else:
    print("Amount not withdrawn as it is less than or equal to 0")