import re



def main():
    print(count(input("Text: ")))


def count(s):
    count = 0
    pattern = r"(um)"
    match = re.findall(pattern,s,re.IGNORECASE)
    if match:
        matched_um = match.groups()
        for _ in range(len(matched_um)):
            count += 1
    return count



if __name__ == "__main__":
    main()
