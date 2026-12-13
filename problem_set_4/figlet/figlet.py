import sys
import random
#len = 549

from pyfiglet import Figlet
figlet = Figlet()


if len(sys.argv) == 1:
    text = input("Input: ")
    anyNumber = random.randint(1, 549)
    font = figlet.getFonts()
    figlet.setFont(font=font[anyNumber])
    print(f"Output: {figlet.renderText(text)}")

elif len(sys.argv) == 3:
    if sys.argv[1] == "-f" or sys.argv[1] == "--font":
        if sys.argv[2] in figlet.getFonts():
            text = input("Input: ")
            nameOfTheFont = sys.argv[2]
            figlet.setFont(font=nameOfTheFont)
            print(f"Output: {figlet.renderText(text)}")
        else:
            sys.exit("Invalid usage")

    else:
        sys.exit("Invalid usage")

else:
    sys.exit("Invalid usage")



