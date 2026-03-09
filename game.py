import random

print("--------------- Welcome to random guess game ----------------")

secret_number = random.randint(1, 100)
count = 0
while True:
    guess= int(input("Enter a number between 1 and 100:  "))
    count += 1
    try:
        if guess < 1 or guess > 100:
            print("enter a number between 1 and 100")
        
        elif secret_number > guess:
            print("The guess if too low.")
        elif secret_number < guess:
            print("The guess is too high.")
        else:
            print(f"Bravo! You guessed right it took you {count} attempts. the")
            break
    except TypeError:
        print("Please enter an integer value")
