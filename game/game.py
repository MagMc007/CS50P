from random import randint


def main():
    while True:
        n = input("Level: ")
        if not n.isdigit():
            pass
        n=int(n)
        if n < 0 :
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
