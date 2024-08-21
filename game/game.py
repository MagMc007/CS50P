from random import randint


def main():
    while True:
        n = int(input("Level: "))
        if n < 0:
            pass
        else:
            break
    integer = randint(1, n)

    while True:
        guess = int(input("Guess: "))
        if guess < 0:
            pass
        else:
            break

    if guess > integer:
        print("Too large!")
        
    elif guess < integer:
        print("Too small!")
    else:
        print("Just right!")


if __name__ == "__main__":
    main()
