from datetime import date
import inflect
p = inflect.engine()
import sys



def main():
    birthday = input("Date of Birth: ")
    time = minutes(birthday)
    print(time)


def minutes(birthday):
    try:
        year, month, day = birthday.split("-")
        year, month, day = int(year), int(month), int(day)
        idk = date(year, month, day)
    except ValueError:
        sys.exit("Invalid date")
    today = date.today()
    total_time = today - idk
    total_minutes = total_time.days * 24 * 60
    total_minutes_in_words = p.number_to_words(total_minutes)
    total_minutes_in_words = total_minutes_in_words.replace("and ", "")

    return f"{total_minutes_in_words.capitalize()} minutes"


if __name__ == "__main__":
    main() 
