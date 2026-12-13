import sys
import csv
from tabulate import tabulate #grid and github (formats)
import cowsay

def main():
    while True:
        button = home()
        if button == "a":
            try:
                Notes.add_note()
            except ValueError:
                print("\nTitle already exists")
        elif button == "r":
            Notes.remove_note()
        elif button == "u":
            Notes.update()
        elif button == "ra":
            remove_all_notes()
        elif button == "e":
            goodbye("This was my CS50 Proyect!")
        else:
            print("please enter a valid key")

# Remove's all elementes on notes.csv
def remove_all_notes():
    with open("notes.csv", 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=["Title", "Note"])
            writer.writeheader()
            print("\nAll notes removed succesfully!")

# Prints a table with all available buttons that the user can press
def buttons():
    buttons = [["a: add note", "r: remove note", "u: update note", "ra: remove all notes", "e: exit program"]]
    print(tabulate(buttons, tablefmt="github"))


# home act's as the principal menu, after each action is done we come back to home.
# home returns a str that is the action that the user chose from the buttons options
def home():
    print("\n")
    Notes.open_notes()
    print("\n \n")
    print("Press a button:")
    buttons()
    button = input("\nWhat do you want to do? ").lower().strip()
    return button


# Creates a list with all data form a csv (DictReader)
def list_data(file):
    with open(file, "r") as f:
            reader = csv.DictReader(f)
            data = list(reader)
    return data


# Final message and exit the program
def goodbye(text):
    print("\n\n\n")
    cowsay.cow(text)
    print("\n")
    sys.exit()


class Notes:
    def __init__(self, title, note):
        self.title = title
        self.note = note
        with open("notes.csv", "a") as f:
            writer = csv.DictWriter(f, fieldnames=["Title", "Note"])
            writer.writerow({"Title": self.title, "Note": self.note})

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, title):
        titles = []
        data = list_data("notes.csv")

        for row in data:
            titles.append(row["Title"])

        if title.title().strip() in titles:
            raise ValueError("Title already exists")
        self._title = title

    @classmethod
    def remove_note(cls):
        # Prompts the user for the title of the note, then eliminate the note from notes.csv
        note = input("Which note do you want to remove?: ").title().strip()
        data = list_data("notes.csv")

        # Check if title exists
        titles = [row["Title"] for row in data]
        if note not in titles:
            print("\nTitle does not exist")
            return

        data_without_rm = [row for row in data if row["Title"] != note]

        if len(data_without_rm) == len(data):
            print(f"\nNote \"{note}\"not found")

        with open("notes.csv", 'w') as file:
            writer = csv.DictWriter(file, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data_without_rm)

        print("\n Note removed succesfully!")

    @classmethod
    def update(cls):
        # Prompts the user for the title of the note, then change it's title.
        note = input("Which note do you want to update?: ").title().strip()
        data = list_data("notes.csv")

        # Check if title exists
        titles = [row["Title"] for row in data]
        if note not in titles:
            print("\nTitle does not exist")
            return

        update = input("Write new note: ").capitalize()

        for row in data:
            if row["Title"] == note:
                row["Note"] = update

        with open("notes.csv", 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)


    @classmethod
    def add_note(cls):
        title = input("Title: ").title().strip()
        note = input("Note: \n").capitalize()
        return cls(title, note)


    @classmethod
    def open_notes(cls):
        with open("notes.csv", "r") as f:
            reader = csv.reader(f)
            data = list(reader)
        print(tabulate(data, headers="firstrow", tablefmt="grid"))



if __name__ == "__main__":
    main()
