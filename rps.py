import random
while True:
    guess = input("Rock, paper, scissors? (r/p/s): ").strip().lower()
    answers = ["r","p","s"]
    emoji = {'r':"🥊","p":"📃","s":"✂"}
    comp_chosed  = random.choice(answers)
    if guess not in answers:
        print("please just choose between (r/p/s) only!")
    elif guess == comp_chosed:
        print(f"you chosed {emoji[guess]}")
        print(f"the comp chosed {emoji[comp_chosed]}")
        print("draw")
    elif \
        (guess == "r" and comp_chosed == "s") or \
        (guess == "p" and comp_chosed == "r") or \
        (guess == "s" and comp_chosed == "p"):
            
        print(f"you chosed {emoji[guess]}")
        print(f"the comp chosed {emoji[comp_chosed]}")
        print("you win")
        while True:
            guess2 = input("continue(y/n): ").strip().lower()
            if guess2 == "y":
                print("okay")
                break
            elif guess2 == "n":
                print("goodbye")
                exit()
            else:
                print("choose only between (y/n): ")
    else:
        print(f"you chosed {emoji[guess]}")
        print(f"the comp chosed {emoji[comp_chosed]}")
        print("you lose")
