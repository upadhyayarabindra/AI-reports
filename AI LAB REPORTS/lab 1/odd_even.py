num1 = int(input("enter the first number "))
num2 = int(input("enter the second number "))
total = num1 + num2 
if total % 2 == 0:
    print(f"the sum is {total}")
    print(f"{total} is even number ")
else :
    print(f" the sum is {total}")
    print(f"{total} is odd number")