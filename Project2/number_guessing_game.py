import random

number = random.randint(1, 100)

while True:
    answer = input("Guess the number between 1 and 100: ")

    if answer.isdigit():
        answer = int(answer)
        if answer == number:
            print("Congratulations! You guessed the number.")
            break
        elif answer > number:
            print("Too high!")
        else:
            print("Too low!")
    else:
        print("Print enter a valid number")
