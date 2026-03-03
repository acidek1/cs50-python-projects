from pyfiglet import Figlet
import random
import sys
def font():
    figlet = Figlet()
    figlet.getFonts()
    if len(sys.argv) == 3:
        if sys.argv[1] == "-f" or sys.argv[1] == "-font":
            f = sys.argv[2]
        else:
            sys.exit("First argument should be -f or -font")
    elif len(sys.argv) == 1:
        f = random.choice(figlet.getFonts())
    else:
        sys.exit("Too many or few arguments")
    figlet.setFont(font=f)
    s = input("What text u want to see in this font: ")
    print(figlet.renderText(s))
font()
