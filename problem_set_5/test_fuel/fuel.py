def main():
    while True:
        fraction = input("Fraction: ")
        try:
            percentage = convert(fraction)
            break
        except (ValueError, ZeroDivisionError):
            print("Invalid input, try again.")  # Mensaje opcional

    print(gauge(percentage))


def convert(fraction):
    try:
        x, y = fraction.split("/")
        x, y = int(x), int(y)

        if x > y:
            raise ValueError("Numerator cannot be greater than denominator")

        return round((x / y) * 100)

    except (ValueError, ZeroDivisionError):
        raise


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
