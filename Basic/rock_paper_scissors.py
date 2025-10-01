import random

ROCK = 'r'
PAPER = 'p'
SCISSORS = 's'
emojis = {ROCK: '🪨', PAPER: '📃', SCISSORS: '✂️'}
choices = tuple(emojis.keys())


def get_user_choice():
    while True:
        user_choices = input('Choose Rock, Papar & Scissors (r/p/s): ').lower()
        if user_choices in choices:
            return user_choices
        else:
            print('Invalid Choice!')


def display_choices(user_choices, computer_choice):
    print(f'You choose: {emojis[user_choices]}')
    print(f'Computer Choose: {emojis[computer_choice]}')


def determine_winner(user_choices, computer_choice):
    if user_choices == computer_choice:
        print("Tie!")
    elif (
        (user_choices == ROCK and computer_choice == SCISSORS) or
        (user_choices == SCISSORS and computer_choice == PAPER) or
            (user_choices == PAPER and computer_choice == ROCK)):
        print('You win!')
    else:
        print('You lose!')


def play_game():
    while True:
        user_choices = get_user_choice()
        computer_choice = random.choice(choices)

        display_choices(user_choices, computer_choice)

        determine_winner(user_choices, computer_choice)

        should_continue = input('continue (y/n): ').lower()
        if should_continue == 'n':
            break


play_game()
