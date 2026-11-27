import random


while True:
        try:
            level = int(input("Level: "))

            number = random.randint(1,level)

            if level < 0:
                  continue

            break

        except ValueError:
             continue

while True:
    try:
        guess = int(input("Guess: "))

        if guess < 0:
            continue
        if guess < number:
            print("Too small!")
            continue

        if guess > number:
            print("Too large!")
            continue

        if guess == number:
            print("Just right!")
            break
    except ValueError:
         continue



