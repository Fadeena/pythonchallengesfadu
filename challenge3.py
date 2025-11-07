import random
user_score = 0
computer_score = 0

while True:
    x="stone","paper","scissor"
    print(x)
    ug=input("enter your choice:")
    cg=random.choice(x)
    print("computer guess is",cg)
    if ug=="stone" and cg=="scissor" or ug=="scissor" and cg=="paper" or ug=="paper" and cg=="stone":
        print("user win")
        user_score+=1
        print("computer score is",computer_score)
        print("user score is:",user_score)
        r = int(input("1 = play again \n2=exit"))
        if r == 2:
            break
    elif  ug=="scissor" and cg=="stone" or ug=="stone" and cg=="paper" or ug=="paper" and cg=="scissor":
        print("computer win")
        computer_score+=1
        print("computer score is:",computer_score)
        print("user score is:",user_score)
        r = int(input("1 = play again \n2=exit"))
        if r == 2:
            break
    elif ug==cg :
        print("It's a draw")
        print("computer score is:", computer_score)
        print("user score is:", user_score)
        r = int(input("1 = play again \n2=exit"))
        if r == 2:
            break
    else:
        print("Invalid option")

