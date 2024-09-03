import sys

try:
    if len(sys.argv)==2:
        fl_nm,extension=file_name.split(".")
        if extension != "py" :
            sys.exit("Not a python file")
    elif len(sys.argv)<2:
        sys.exit("Too few command-line arguments")
    else:
        sys.exit("Too many command-line arguments")
except IndexError:
    sys.exit("Too few command_line arguments")
except NameError:
    sys.exit("Not a Python file")



