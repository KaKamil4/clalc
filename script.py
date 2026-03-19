
import random

losowe = random.randint(1, 10)






tries = 0
while True:
    uzyt = int(input("Guess a number between 1 and 10: "))
    tries = tries + 1

    if uzyt > 10 or uzyt < 1:
        print("You need to pick a number between 1 and 10")
    elif uzyt == losowe and tries == 1:
        print("You guessed right on the first try")
        break
    elif uzyt > losowe:
        print("Too high!")
    elif uzyt < losowe:
        print("Too low!")
    elif uzyt == losowe and tries > 1:
        print("You guessed the number correctly in", tries, "tries")
        break