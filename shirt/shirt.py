import sys


def get_file_name():
    try:
        if len(sys.argv) > 3:
            sys.exit("Too many command-line arguments")
        elif len(sys.argv) < 3:
            sys.exit("Too few command-line arguments")
        else:



def check_file(file_name):
    if file_name[1].endswith((".png",".jpeg","jpg",".PNG",".JPEG","JPG"))
        sys.exit("Not a  file")
    return True
