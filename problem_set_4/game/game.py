import random

while True:
    try:
        n = int(input("Level: "))
        if n > 0:
            random_number = random.randint(1, n)
            guess = int(input("Guess: "))
            if guess > 0:
                while True:
                    if guess < random_number:
                        print("Too small!")
                        guess = int(input("Guess: "))
                        pass
                    elif guess > random_number:
                        print("Too large!")
                        guess = int(input("Guess: "))
                        pass
                    else:
                        print("Just right!")
                        break
                break
            else:
                pass
        else:
            pass
    except ValueError:
        pass

