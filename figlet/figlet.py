import sys
from random import choices
from pyfiglet import Figlet

figlet=Figlet()


def main():

    if len(sys.argv)==1:
        user_input = input()
        font=choices(figlet.getFonts())
        font=figlet.setFont(font=font)
        print(figlet.renderText(user_input))

    else:
        font=figlet.setFont(font=sys.argv[2])
        if font != "-f" and font != "--font":
            sys.exit("Invalid Usage")
        if not sys.argv[2] in figlet.getFonts():
            sys.exit('Invalid usage')
        user_input=input()

        print(figlet.renderText(user_input))






    print(figlet.rendertext(user_input))

if __name__=='__main__':
    main()
