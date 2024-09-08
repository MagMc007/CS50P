import sys


def get_file_name():
    try:
        if len(sys.argv) > 3:
            sys.exit("Too many command-line arguments")
        elif len(sys.argv) < 3:
            sys.exit("Too few command-line arguments")
        else:
            if
    

def check_file(file_name):
    if file_name.endswith((".png",".jpeg",".jpg",".PNG",".JPEG",".JPG"))
        sys.exit("Not a  file")
    return True
