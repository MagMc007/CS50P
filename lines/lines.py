import sys

def main():
    file_name=get_file_name()
    print(line_count(file_name))

#get the proper file name
def get_file_name():
    try:
        if len(sys.argv)==2:
            _,extension=sys.argv[1].split(".")
            if extension != "py" :
                sys.exit("Not a python file")
        elif len(sys.argv)<2:
            sys.exit("Too few command-line arguments")
        else:
            sys.exit("Too many command-line arguments")
        return sys.argv[1]

    except NameError:
        sys.exit("Not a Python file")

#getting the line count
def line_count(file_name):
    try:
        line_count = 0
        with open(file_name) as file:
            for line in file:
                line=line.strip()
                if line.startswith("#") or line.isspace():
                    pass
                else:
                    line_count += 1
            stripped_line = line.strip()
                if stripped_line.startswith("#") or not stripped_line:
                    continue
                line_count += 1
        return line_count

    except FileNotFoundError:
        sys.exit("File does not exist")


if __name__=="__main__":
    main()

