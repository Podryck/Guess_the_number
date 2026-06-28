import random

random_number = random.randint(1, 20)
attempts = int(input("Amount of attempts: "))

print("You have", attempts, "attempts")
print("Don't cheat! You are guessing number", random_number)

won = False

while attempts > 0:
    my_guess = int(input("Guess number: "))

    if my_guess == random_number:
        print("You guessed the right number!")
        won = True
        break

    elif my_guess < random_number:
        print("Too low!")

    else:
        print("Too high!")

    attempts -= 1
    print("You have", attempts, "left")

if won:
    print("Game completed!")
else:
    print("Game over! The number was:", random_number)
