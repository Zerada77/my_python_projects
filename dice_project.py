import random
trails = 3
password = "zerada@77"
ques1 = input("please enter your password first: ")
while trails > 0:
    if ques1 == password:
        print("password enterd right")
        ques = input("roll the dice? (y/n): ").lower().strip()
        if ques == "y":
            num1 = random.randint(1,6)
            num2 = random.randint(1,6)
            print(f"({num1},{num2})")
        elif ques == "n":
            print("thanks for playing see u")
            break
        else:
            trails -=1
            print(f"invalid choice! your trails is {trails}")
    else:
        print("you have entered a wrong password! ")