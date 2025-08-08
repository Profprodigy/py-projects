import random as rd
print("------------------Rock, Paper, Scissors Game------------------")
rps = ['rock', 'paper', 'scissors']
again = 'yes'
while again.lower == 'yes' or 'y':
    ans = input("Rock, Paper, Scissors: ")
    ans = ans.lower()
    value = rd.sample(rps, 1)
    value = value[0]
    print(value)
    if ans == value:
        print("Draw")
    elif (ans == 'rock' and value == 'scissors') or (ans == 'paper' and value == 'rock') or (ans == 'scissors' and value == 'rock'):
        print("Win")
    else:
        print("Lose")

    again = input("Again? ")