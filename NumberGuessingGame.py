import random

name = str(input("Enter your name to begin the game: "))

def message1():
    print("Welcome to the Number Guessing Game! " + name)

def message2():
    print("I'm thinking of a number between 1 and 100.")

message1()
message2()

secret_number = random.randint(1, 100)

guess = int(input("Enter your guess: "))

while guess != secret_number:
    if guess > secret_number:
        print("Too high. Try again.")
        guess = int(input("Enter your guess: ")) 
    elif guess < secret_number:
        print("Too low. Try again.")
        guess = int(input("Enter your guess: "))
    else:
        print("Invalid number.")
        guess = int(input("Enter your guess: "))

print("Congratulations! You guessed the number!")
