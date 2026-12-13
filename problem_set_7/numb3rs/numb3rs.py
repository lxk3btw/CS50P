import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    pattern = r"^([0-9]{1,3})\.([0-9]{1,3})\.([0-9]{1,3})\.([0-9]{1,3})$"
    matches = re.match(pattern, ip)
    if not matches:
        return False

    for group in matches.groups():
        if int(group) < 0 or int(group) > 255:
            return False

    return True


if __name__ == "__main__":
    main()
