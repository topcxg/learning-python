import random

random_number = random.randint(1, 100)
attempts = 0

while True:
  guess = int(input("Choose a number between 1 and 100 (letters will crash the program) "))
  if guess == random_number:
    attempts += 1
    print(f"Congrats, the number was {random_number}, it took you {attempts} guesses.")
    again = input("Would you like to play again? (y/n)")
    while again == "y":
      random_number = random.randint(1, 100)
      attempts = 0
      # number is always same after first y
      # need to add break to n
      while True:
        guess = int(input("Choose a number between 1 and 100 (letters will crash the program) "))
        if guess == random_number:
          attempts += 1
          print(f"Congrats, the number was {random_number}, it took you {attempts} guesses.")
          again = input("Would you like to play again? (y/n) ")
        elif guess > random_number:
              attempts += 1
              print("Too high.")
        elif guess < random_number:
              attempts += 1
              print("Too low.")
    if again == "n":
      break
  elif guess > random_number:
    attempts += 1
    print("Too high.")
  elif guess < random_number:
    attempts += 1
    print("Too low.")