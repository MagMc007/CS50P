import sys

#file_name=sys.argv[1]

if len(sys.argv[1])==2:
    fl_nm,extension=file_name.split(".")
    if extension != "py" :
        sys.exit("Not a python file")
elif len(sys.argv[1])<2:
    sys.exit("Too few command-line arguments")
else:
    sys.exit("Too many command-line arguments")





