import re

def main():
    print(convert(input("Hours: ")))

def convert(s):
    pattern = r"(?P<first_hour>1[0-2]|0?[1-9]):?(?P<first_minute>[0-5][0-9])? (?P<first_m>AM|PM) to (?P<second_hour>1[0-2]|0?[1-9]):?(?P<second_minute>[0-5][0-9])? (?P<second_m>AM|PM)"
    matches = re.fullmatch(pattern, s)
    if not matches:
        raise ValueError("Invalid input format")
    first_hour = int(matches.group("first_hour"))
    first_minute = matches.group("first_minute") or "00"
    first_m = matches.group("first_m")

    second_hour = int(matches.group("second_hour"))
    second_minute = matches.group("second_minute") or "00"
    second_m = matches.group("second_m")

    if int(first_minute) >= 60 or int(second_minute) >= 60:
        raise ValueError("Invalid minutes")

    first_24 = convert_hour(first_hour, first_m)
    second_24 = convert_hour(second_hour, second_m)

    return f"{first_24:02}:{first_minute} to {second_24:02}:{second_minute}"

def convert_hour(hour, period):
    if period == "PM":
        return hour + 12 if hour != 12 else 12
    else:
        return 0 if hour == 12 else hour


if __name__ == "__main__":
    main()

# 9:00 AM to 5:00 PM
