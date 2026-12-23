import random

secret = random.randint(1, 20)
print("I'm thinking of a number between 1 and 20.")

while True:
    guess = int(input("Take a guess: "))
    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        print("You got it!")
        break
