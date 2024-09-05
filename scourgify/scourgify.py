import sys

def check_file(file_name):
    file_name=file_name.split(".")

    if file_name[1]!="csv":
        sys.exit("Not a csv file")
    


def get_file():
    try:
        if len(sys.argv) > 3:
            sys.exit("Too many command-line arguments")
        elif len(sys.argv) < 3:
            sys.exit("Too few command-line arguments")
        else:


    except ValueError:
        sys.exit("Not a CSV file")
