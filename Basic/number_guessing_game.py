import random

random_number = random.randint(1, 100)
while True:
    try:
        guess = int(input("Guess the number between 1 to 100: "))

        if guess < random_number:
            print("Too Low! Try Again")
        elif guess > random_number:
            print('Too High! Try Again')
        else:
            print('Congratulations! You guessed the right number.')
            break
    except ValueError:
        print('Please Enter a valid number!')