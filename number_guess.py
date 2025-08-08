import random as rd
top = input("Enter a number: ")
while not top.isdigit():
    top = input("Please input a numeric value!")
while int(top) <= 0:
    top = input("Please enter a number greater than zero")
top = int(top)
num = rd.randint(1, top)
print("--------------------------------------------------------------------------------------------------------------")
print(f"A random number has been chosen between 1 and {top}.\nHow many tries would it take till you guess the number")
ans = int(input("Enter a number: "))
if ans == num:
    print("Beautiful! You got it on your first try")
count = 1
while ans != num:
    if (ans > num):
        print("Your answer is too big")
    else:
        print("Your answer is too small")
    ans = int(input("Try again: "))
    count += 1
print(f"It took you {count} tries")