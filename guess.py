import random

number = random.randint(1, 50)
guess = 0
attempts = 0
max_attempts = 2


while guess != number and attempts < max_attempts:
    guess = int(input("Enter Guess: "))
    attempts += 1
    if guess < number:
        print("Guess Higher!")
    elif guess > number:
        print("Guess lower!")
# else:
#  print("You Won")
# Final result
if guess == number:
    print(f"You won in {attempts} attempt(s)!")
else:
    print(f"Sorry, you ran out of attempts! The number was {number}.")
