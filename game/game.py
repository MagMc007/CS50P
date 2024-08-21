from random import randint


def main():
    while True:
        n = int(input("Level: "))
        if n < 0 or n.isnum():
            pass
        else:
            break
    integer = randint(1, n)

    while True:
        guess = int(input("Guess: "))
        if guess < 0:
            pass
        elif guess > integer:
            print("Too large!")
            pass

        elif guess < integer:
            print("Too small!")
            pass
        else:
            break

    print("Just right!")


if __name__ == "__main__":
    main()
