import sys

def check_file(file_name):
    if not file_name.endswith((".png",".jpeg",".jpg",".PNG",".JPEG",".JPG"))
        sys.exit("Not a  file")
    return True


def get_file_name():
    try:
        if len(sys.argv) > 3:
            sys.exit("Too many command-line arguments")
        elif len(sys.argv) < 3:
            sys.exit("Too few command-line arguments")
        else:
            if check_file(sys.argv[1]) and check_file(sys.argv[2]):
                




