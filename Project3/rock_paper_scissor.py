import random

choices = ('r', 'p', 's')
emojis = {
    'r': ' 🪨',
    'p': '📄',
    's': '✂️'
}


def prompt_user(prompt, validation):
    while True:
        answer = input(prompt).lower()

        try:
            assert answer in validation
            return answer
        except AssertionError:
            print("Invalid choice!")


while True:
    user_choice = prompt_user("Rock, paper or scissor? (r/p/s): ", choices)
    computer_choice = random.choice(choices)

    print("You chose:", emojis[user_choice])
    print("Computer chose: ", emojis[computer_choice])

    user_id = choices.index(user_choice)
    computer_id = choices.index(computer_choice)

    if user_choice == computer_choice:
        print("It's a tie!")

    elif user_choice == 's' and computer_choice == 'r':
        print("You lose!")

    elif user_id > computer_id:
        print("You win!")

    else:
        print("You lose!")

    user_choice = prompt_user("Continue? (y/n): ", ("y", "n"))
    if user_choice == "n":
        break