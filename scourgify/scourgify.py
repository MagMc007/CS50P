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

def crt_nw_file(file_names):
    data=[]
    try:
        with open(file_names[1]) as file:
            reader=DictReader(file)
            for row in reader:
                first_name,last_name=row["name"].split(",").
                data.append({"first_name":first_name,"last_name":last_name.strip(),"house":row["house"]})
       with open(file_names[2],"a") as file:
            for info in data:
               writer=DictWriter(file)




    except FileNotFoundError:
        sys.exit(f"Could not read {file_names[1]}")

