import csv
import sys
from tabulate import tabulate 

if len(sys.argv) == 2:
    file = sys.argv[1]
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")
else: sys.exit("Too few command-line arguments")

if file.endswith(".csv"):
    try:
        with open(file, "r") as f:
            reader = csv.reader(f)
            data = list(reader)
    except FileNotFoundError:
        sys.exit("File does not exist")
else: sys.exit("Not a CSV file")

print(tabulate(data, headers="firstrow", tablefmt="grid"))
