import random
while True:
    print("--rock or paper or sissocrs--")
    guess = input("please choose between them (r/p/s): ").strip().lower()
    choices = ("r","p","s")
    com_choice = random.choice(choices)
    if guess == com_choice:
        print(f"you choose {guess}")
        print(f"computer choose choose {com_choice}")
        print("draw try again! ")
    elif ((guess == "r" and com_choice == "s")
        or (guess == "s" and com_choice == "p")
        or (guess == "p" and com_choice == "r")):
        print(f"you choose {guess}")
        print(f"computer choose choose {com_choice}")
        print("you win computer lose")
    elif guess not in choices:
        print("please choose between the choice you have only!")
    else:
        print(f"you choose {guess}")
        print(f"computer choose choose {com_choice}")
        print("computer is winning try again")

