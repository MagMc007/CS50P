import re



def main():
    print(parse(input("HTML: ")))


def parse(s):
    pattern = r"https?://(?:www\.)?youtube\.com/embed/(.+)"
    match=re.fullmatch(pattern,s)
    if match:
        return f"https://youtu.be/{match.group(1)}"
    return



if __name__ == "__main__":
    main()
