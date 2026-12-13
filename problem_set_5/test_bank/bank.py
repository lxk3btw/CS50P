def main():
    greeting = input("Greeting: ")
    idk = value(greeting)
    print(idk)

def value(greeting):
    try:
        greeting = greeting.strip().lower()
    except AttributeError:
        raise AttributeError()

    if greeting.startswith("hello"):
        return "$0"
    elif greeting.startswith("h"):
        return "$20"
    else:
        return "$100"


if __name__ == "__main__":
    main()



