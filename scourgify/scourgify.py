import sys
import csv

def check_file(file_name):
    file_name=file_name.split(".")

    if file_name[1]!="csv":
        sys.exit("Not a csv file")
    return True


def get_files_names():
    try:
        if len(sys.argv) > 3:
            sys.exit("Too many command-line arguments")
        elif len(sys.argv) < 3:
            sys.exit("Too few command-line arguments")
        else:
            if not (check_file(sys.argv[1]) and check_file(sys.argv[2])):
                sys.exit("Not a csv file")
        return sys.argv

    except ValueError:
        sys.exit("Not a CSV file")

def read_existing_file(file_name):
    data=[]
    try:
        with open(file_name[1]) as file:
            reader=DictReader(file)
            for row in reader:
                first_name,last_name=row["name"].split(",").
                data.append({"first_name":first_name,"last_name":last_name.strip(),"house":row["house"]})
        return data
    except FileNotFoundError:
        sys.exit(f"Could not read {file_names[1]}")
def write_new_file(file_name):
    with open(file_name[2],"a") as file:







