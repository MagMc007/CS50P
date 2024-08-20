import sys
from pyfiglet import Figlet

figlet=Figlet()


def main():
    if len(sys.argv)==1:
        req_font=
    if font != "-f" or font != "--font":
        sys.exit("Invalid Usage")
    if not sys.argv[2] in figletgetFonts():
        sys.exit('Invalid usage')

    user_input = input()

    req_font = sys.argv[2]


    print(figlet.rendertext(user_input))

if __name__=='__main__':
    main()
