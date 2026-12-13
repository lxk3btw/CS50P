import sys

if len(sys.argv) == 2:
    file = sys.argv[1]
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")
else: sys.exit("Too few command-line arguments")

if file.endswith(".py"):
    try:
        with open(file, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        sys.exit("File does not exist")
else: sys.exit("Not a Python file")


total_lines = len(lines)
for line in lines:
    line = line.lstrip()
    if line.startswith("#"):
        total_lines = total_lines - 1
    elif line == "":
        total_lines = total_lines - 1
print(total_lines)
