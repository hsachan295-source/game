import random

num = random.randint(1,100)

tries = 0

while True:
  guessed = int(input("Guess the number between 1 and 100: "))
  tries += 1  

  if guessed == num:
    print(f"Congratulations! You guessed the correct number in {tries} tries .")
    break
  elif guessed < num:
    print("to low try again")
  elif guessed > num:
    print("to high try again")
  else:
    print("invalid input")






