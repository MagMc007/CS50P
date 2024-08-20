import sys
import pyfiglet


def main():
    font = sys.argv[1]
    if font != "-f" or font != "--font":
        sys.exit("Invalid Usage")
    req_font = sys.argv[2]
    figlet = pyfiglet.Figlet(font=req_font)
    user_input = input()
    print(figlet.rendertext(user_input))

if __name__=="__main__':
    main()
