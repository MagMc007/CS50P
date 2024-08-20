import sys
import pyfiglet
def main():
    font=sys.argv[1]
    if font!='-f' or font!='--font':
        sys.exit('Invalid Usage')
    req_font=sys.argv[1]
    figlet=pyfiglet.Figlet(font=req_font)
    user_input=input()
    print(figlrt.rendertext(user_input))
main()




