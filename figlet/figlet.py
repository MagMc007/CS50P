import sys
from random import choices
from pyfiglet import Figlet

figlet=Figlet()


def main():
    
    if len(sys.argv)==1:
        req_font=choices(figlet.getFonts())

    elif font != "-f" or font != "--font":
        sys.exit("Invalid Usage")
    elif not sys.argv[2] in figletgetFonts():
        sys.exit('Invalid usage')

    user_input = input()




    print(figlet.rendertext(user_input))

if __name__=='__main__':
    main()
