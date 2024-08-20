import sys
from random import choices
from pyfiglet import Figlet

figlet=Figlet()


def main():

    if len(sys.argv)==1:
        font=choices(figlet.getFonts())
    elif font == "-f" and font == "--font":
        font=figlet.setFont(font=sys.argv[2])
        if not sys.argv[2] in figlet.getFonts():
            sys.exit('Invalid usage')

        user_input=input()
    
        print(figlet.renderText(user_input))
    else:
        sys.exit('Invalid usage')

if __name__=='__main__':
    main()
