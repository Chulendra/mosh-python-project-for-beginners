import random

def prompt_user():
    while True:
        answer = input("Roll the dice? (y/n): ").lower()

        try:
            assert answer in ["y", "n"]
            return answer
        except AssertionError:
            print("Invalid choice!")


while True:
    user_answer = prompt_user()
    if user_answer == "y":
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)

        print(f"({die1}, {die2})")
    else:
        print("Thanks for playing!")
        break
