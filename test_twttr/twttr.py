def main():
    text = input()
    print(f"Output:{shorten(text)}")


def shorten(word):
    vowels = ["A", "E", "I", "O", "U", "a", "e", "i", "o", "u"]
    shortened = str()
    for letter in word:
        if letter not in vowels:
            shortened += letter
    return shortened


if __name__ == "__main__":
    main()
