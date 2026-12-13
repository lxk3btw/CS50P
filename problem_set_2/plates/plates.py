def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

letters = "abcdefghijklmnopqrstuvwxyz"
numbers = "1234567890"

def is_valid(s):
    if maxmincharacters(s) and starts_with_2_letters(s) and no_periods_etc(s) and between(s):
        return True
    else:
        return False

def starts_with_2_letters(x):
    x = x.lower()
    if x[0] in letters and x[1] in letters:
        return True
    else:
        return False

def maxmincharacters(x):
    if 6 >= len(x) >= 2:
        return True
    else:
        return False

def no_periods_etc(x):
    for characters in x:
        if characters == [".", ",", ";", " "]:
            return False
        else:
            return True

def between(x):
    if x.endswith(letters) and numbers in x:
        return False
    else:
        return True


main()
