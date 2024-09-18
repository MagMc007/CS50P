import re



def main():
    print(count(input("Text: ")))


def count(s):
    #count = 0
    pattern = r".*?(um).*?"
    matches = re.findall(pattern,s,re.IGNORECASE)
    if matches:
        return matches.group(1)



if __name__ == "__main__":
    main()
