import re



def main():
    print(count(input("Text: ")))


def count(s):
    count = 0
    pattern = r"\w?,(um),?\w?"
    match = re.findall(pattern,s,re.IGNORECASE)
    if match:
        for _ in range(len(match.groups())):
            count += 1
    return count



if __name__ == "__main__":
    main()
