import random

# Generate random number
number = random.randint(1, 100)

guess = 0

while guess != number:
    guess = int(input("Guess a number between 1 and 100: "))
    
    if guess > number:
        print("Too High")
        
    elif guess < number:
        print("Too Low")
        
    else:
        print("Correct Guess!")
