
import random

print("Welcome to the Guess the Number game!")


secret_number = random.randint(1, 100)

print("I'm thinking of a number between 1 and 100.")

guess = 0

# Continue until the player guesses correctly
while guess != secret_number:

    guess = int(input("Enter your guess: "))

    if guess > secret_number:
        print("Your guess is too high. Guess again.")

    elif guess < secret_number:
        print("Your guess is too low. Guess again.")

    else:
        print("Congratulations! You guessed the number correctly!")
