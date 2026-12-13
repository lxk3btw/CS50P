while True:
    try:
        fraction = input("Fraction: ")
        x, y = fraction.split("/")
        division = int(x)/int(y)
        break
    except ZeroDivisionError:
        pass
    except ValueError:
        pass
    except x > y:
        pass

percentage = round(division * 100)
if 1 >= percentage:
    print("E")
elif percentage >= 99:
    print("F")
else:
    print(f"{percentage}%")

