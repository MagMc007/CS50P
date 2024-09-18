import re



def main():
    print(count(input("Text: ")))


def count(s):
    count = 0
    pattern = r".*?(um).*?"
    match = re.findall(pattern,s,re.IGNORECASE)
    if match:
        return match.groups()



if __name__ == "__main__":
    main()
