import sys
from pyfiglet import Figlet

figlet = Figlet()


def main():
    user_input = input()
    if len(sys.argv)==1:
        print(user_input)
    else:
        font = sys.argv[1]
        req_font = sys.argv[2]

        if font != "-f" and font != "--font":
            sys.exit("Invalid Usage")


        figlet.setFont(font=req_font)
        print(figlet.renderText(user_input))


if __name__ == "__main__":
    main()
