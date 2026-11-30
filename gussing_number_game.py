import random
answer = random.randint(1,100) 
while True:
    try:
        guess = int(input("Guess the number of the game: "))
        if guess > answer:
            print("too high! try again")
        elif guess < answer:
            print("too low! try again")
        else:
            print(f"great job the answer is {answer}")
    except ValueError:
        print("please enter only integer number!")
