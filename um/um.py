import re



def main():
    print(count(input("Text: ")))


def count(s):
    count = 0
    pattern = r"(um)"
    match = re.findall(pattern,s,re.IGNORECASE)
    if match:
        for _ in range(len(match.group())):
            count += 1
    return count/2



if __name__ == "__main__":
    main()
