import random

random_number = random.randint(1, 100)
attempts = 0

while True:
  guess = int(input("Choose a number between 1 and 100 (letters will crash the program)"))
  if guess == random_number:
    attempts += 1
    print(f"Congrats, the number was {random_number}, it took you {attempts} guesses.")
    break
  elif guess > random_number:
    attempts += 1
    print("Too high.")
  elif guess < random_number:
    attempts += 1
    print("Too low.")
# elif guess == 67:
  # print(random_number)