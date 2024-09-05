import sys


def get_file():
    if len(sys.argv)>2:
        sys.exit("Too many command-line arguments")
    elif len(sys.argv)<2:
        sys.exit("Too few command-line arguments")
    else:
        _ , extension=sys.argv[1].split(".")
        if extension != csv:
            sys.exit("Not a CSV file")
            
def tabulate():
    try:
        with open(sys.argv[1]) as file:
            for

    except FileNotFoundError:
        sys.exit("Not a CSV file")
