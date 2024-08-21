import sys
from random import choices
from pyfiglet import Figlet


def main():
    figlet = Figlet()
    # check if coditioins are met
    if len(sys.argv) == 1:
        font = choices(figlet.getFonts())

    elif len(sys.argv) == 3 and (sys.argv[1] in ["-f", "--font"]):

        font = sys.argv[2]

        if font not in figlet.getFonts():
            sys.exit("Invalid usage")

    else:
        sys.exit("Invalid usage")

    user_input = input()
    figlet.setFont(font=font)
    print(figlet.renderText(user_input))


if __name__ == "__main__":
    main()
