import random

guesses = []
attemps = 0

def game(name=None):
    global guesses, attemps
    print("Welcome!")
    if name is None:
        name = input("What is your name? ")
    print(f"Hello, {name}!")
    
    if name.lower() == "gustav":
        print("Hey, that's my name too! Let's play a game together.")
    else:
        print("Nice to meet you! I'm Gustav. Let's play a game together.")

    print("Let's play a guessing game. I'm thinking of a number between 1 and 70.")
    random_number = random.randint(1, 70)
    attempts = 0
    guesses = []
    while True:
        guess = input("Take a guess: ")
        attempts += 1
        
        if not guess.isdigit():
            print("Please enter a valid number.")
            continue
        
        guess = int(guess)
        if guesses.count(guess) > 0:
            print("You've already guessed that number. Do you even know how to play?")
        guesses.append(guess)
        
        if attempts > 50:
            print(f"Still waiting...")

        if guess < random_number:
            print("Too low! Try again.")
        elif guess > random_number:
            print("Too high! Try again.")
        elif guess == random_number:
            if attempts == 1:
                print(f"Wow, {name}! You guessed the number {random_number} on your first try! Impressive!")
            elif attempts < 5:
                print(f"Great job, {name}! You guessed the number {random_number} in just {attempts} attempts!")
            elif attempts < 15:
                print(f"Good work, {name}! You've guessed the number {random_number} in {attempts} attempts!")
            elif attempts < 35:
                print(f"Okay, {name}! You've guessed the number {random_number} in {attempts} attempts!")
            elif attempts < 60:
                print(f"I was wondering if you will ever get it, {name}! You've guessed the number {random_number} in {attempts} attempts!")
            else:
                # really bad ending
                print(f"I played this game for 10 years and I never guessed the number {random_number} in {attempts} attempts. You are a true master of guessing, {name}!")
                print("Just kidding! You are horrible at this game. Maybe you should try something else.")
            break
    goodbye = input("Do you want to play again? (yes/NO): ")
    if goodbye.lower() == "yes" or goodbye.lower() == "y":
        if attempts > 65:
            print("Why...?")
        game(name)
    else:
        if attempts < 65:
            print(f"Thanks for playing, {name}!")
        else:
            print(f"Never come back, {name}! You are a terrible guesser! Goodbye!")

game()