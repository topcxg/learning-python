import random
import sys
random_number = random.randint(1, 100)
attempts = 0
while True:
  guess = int(input("Choose a number between 1 and 100 (letters will crash the program)"))
  if guess == random_number:
    print(f"Congrats, the number was {random_number}, it took you {attempts} guesses.")
    attempts += 1
    sys.exit()
  elif guess > random_number:
    print("Too high.")
    attempts += 1
  elif guess < random_number:
    print("Too low.")
    attempts += 1
# elif guess == 67:
  # print(random_number)