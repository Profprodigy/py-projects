import random as rd
print("------------Welcome to my quiz------------")
w_play = input("Do you want to play? ")
if w_play.lower() == 'yes' or w_play.lower() == 'y':
    print("Great! Let's play")
else:
    quit()
questions = [
    'What does CPU stand for? ',
    'What is the third planet from the sun? ',
    'How many teeth does a full grown man have? ',
    'What is the square root of 16? ',
    'What does php stand for? ',
    'Name a programming language you know: ',
    'Bonus question :) What is the magic word? '
]
answers = [
    ['central processing unit'],
    ['earth'],
    ['32', 'thirty two', 'thirty-two'],
    ['four', '4'],
    ['hypertext preprocessor'],
    ['php', 'python', 'c', 'c++', 'c#', 'java', 'javascript', 'go'],
    ['please', 'abracadabra']
]
stack = [0,1,2,3,4,5,6]
quiz = [0]*5
for i in range(5):
    quiz[i] = stack.pop(rd.randint(0,6-i))
score = 0
num = 1
for i in quiz:
    print(f"--------------Question {num}--------------")
    ans = input(questions[i])
    if ans in answers[i]:
        score += 1
        print("That's accurate!")
    num +=1

print("--------------DONE--------------")
print(f"Your score is {score/5*100}")