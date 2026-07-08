print("Numbers from 1 to 10")

for number in range(1, 11):
    print(number)

print("Even Numbers")

for number in range(0, 11, 2):
    print(number)

number = int(input("Enter a number: "))

print(f"\nMultiplication Table of {number}")

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")
