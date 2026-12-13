def main():
    plate = input("Plate: ")
    print("Valid" if is_valid(plate) else "Invalid")

def is_valid(s):
    return (
        min_max_characters(s) and
        starts_with_two_letters(s) and
        no_punctuation(s) and
        valid_number_placement(s)
    )

def starts_with_two_letters(s):
    return len(s) >= 2 and s[:2].isalpha()

def min_max_characters(s):
    return 2 <= len(s) <= 6

def no_punctuation(s):
    return all(c.isalnum() for c in s)

def valid_number_placement(s):
    digit_seen = False
    for i, c in enumerate(s):
        if c.isdigit():
            if c == '0' and not digit_seen:  # No puede comenzar con '0'
                return False
            digit_seen = True
        elif digit_seen:  # Si ya apareció un número, no puede haber más letras después
            return False
    return True

if __name__ == "__main__":
    main()
