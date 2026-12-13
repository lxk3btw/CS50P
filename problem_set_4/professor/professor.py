import random

def main():
    level = get_level()
    score = 0

    for _ in range(10):
        x = generate_x(level)
        y = generate_y(level)
        result = x + y
        user_response = int(input(f"{x} + {y} = "))

        if result == user_response:
            score += 1
        else:
            i = 1
            while i < 3:
                print("EEE")
                user_response = int(input(f"{x} + {y} = "))
                if result == user_response:
                    i = i + 4
                    score += 1
                    break
                else:
                    i += 1

            print("EEE")
            print(f"{x} + {y} = {result}")

    print(f"Score: {score}")


def get_level():
    while True:
        level = input("Level: ")
        try:
            level = int(level)
        except ValueError:
            pass
        if level == 1 or level == 2 or level == 3:
            return level
        else: pass


def generate_x(level):
    if level == 1:
        x = random.randint(0, 9)
        return x
    elif level == 2:
        x = random.randint(10, 99)
        return x
    else:
        x = random.randint(100, 999)
        return x


def generate_y(level):
    if level == 1:
        y = random.randint(0, 9)
        return y
    elif level == 2:
        y = random.randint(10, 99)
        return y
    else:
        y = random.randint(100, 999)
        return y


if __name__ == "__main__":
    main()
