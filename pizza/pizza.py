import sys
import csv
from tabulate import tabulate


def main():
    print(tabulate_file(get_file()))


def get_file():
    try:
        if len(sys.argv) > 2:
            sys.exit("Too many command-line arguments")
        elif len(sys.argv) < 2:
            sys.exit("Too few command-line arguments")
        else:
            _, extension = sys.argv[1].split(".")
            if extension != csv:
                sys.exit("Not a CSV file")

        return sys.argv[1]
    except ValueError:
        sys.exit("Not a CSV file")


def tabulate_file(file_csv):
    data = []
    try:
        with open(file_csv) as file:
            reader = csv.reader(file)
            for row in reader:
                data.append(row)

        return tabulate(data, header="firstrow", tablefmt="grid")

    except FileNotFoundError:
        sys.exit("Not a CSV file")


if __name__ == "__main__":
    main()
