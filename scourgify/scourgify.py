import sys
import csv


def main():
    file_names = get_files_name()
    read_file = read_existing_file(file_names)
    write_new_file(file_names, read_file)


def check_file(file_name):
    file_name = file_name.split(".")

    if file_name[1] != "csv":
        sys.exit("Not a csv file")
    return True


def get_files_name():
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
    data = []
    try:
        with open(file_name[1]) as file:
            reader = csv.DictReader(file)
            for row in reader:
                last_name, first_name = row["name"].split(",")
                data.append(
                    {
                        "first_name": first_name,
                        "last_name": last_name.strip(),
                        "house": row["house"],
                    }
                )
        return data
    except FileNotFoundError:
        sys.exit(f"Could not read {file_name[1]}")


def write_new_file(file_name, data):
    with open(file_name[2], "w") as file:
        writer = csv.DictWriter(file, fieldnames = ["first_name ", " last_name", " house"])
        writer.writeheader()
        writer.writerows(data)


if __name__ == "__main__":
    main()
