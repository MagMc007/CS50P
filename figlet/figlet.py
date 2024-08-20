import sys
from random import choices
from pyfiglet import Figlet




def main():
    figlet=Figlet()
#check if coditioins are met
    if len(sys.argv)==1:
        font=choices(figlet.getFonts())

    elif sys.argv[1]== "-f" and sys.argv[1] == "--font":
        font=sys.argv[2]

        if not font in figlet.getFonts():
            sys.exit('Invalid usage')
            
        figlet.setFont(font=font)
        user_input=input()

        print(figlet.renderText(user_input))

    else:
        sys.exit('Invalid usage')

if __name__=='__main__':
    main()
