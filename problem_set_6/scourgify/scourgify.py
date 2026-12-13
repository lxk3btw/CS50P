import csv
import sys


if len(sys.argv) == 3:
    oCsv = sys.argv[1]
    nCsv = sys.argv[2]
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")
else: sys.exit("Too few command-line arguments")

if not oCsv.endswith(".csv"):
    sys.exit("Not a CSV file")
elif not nCsv.endswith(".csv"):
    sys.exit("Not a CSV file")

students = []

try:
    with open(oCsv) as f:
        reader = csv.DictReader(f)
        for row in reader:
            students.append({"name": row["name"], "house": row["house"]})
except FileNotFoundError:
    sys.exit(f"Could not read {oCsv}")


with open(nCsv, "w") as file:
    writer = csv.DictWriter(file, fieldnames=["first", "last", "house"])
    writer.writeheader()
    for student in students:
        last, first = student["name"].strip().split(", ")
        house = student["house"]
        writer.writerow({"first": first, "last": last, "house": house})




