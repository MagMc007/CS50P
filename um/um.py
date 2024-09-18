import re



def main():
    print(count(input("Text: ")))


def count(s):
    count = 0
    pattern = r"\w?,(um),?\w?"
    match = findall(pattern,s)
    





if __name__ == "__main__":
    main()
