import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    src = find_src(s)
    if src == None:
        return None
    pattern = r"^https?://(?:www\.)?youtube\.com/embed/(.+)$"
    matches = re.search(pattern, src)
    code = matches.group(1)
    url = f"https://youtu.be/{code}"
    return url


def find_src(html):
    match = re.search(r'^<iframe.+src="(https?://(?:www\.)?youtube\.com/embed/(.+))"', html)
    if match:
        return match.group(1)
    else: return None

if __name__ == "__main__":
    main()
