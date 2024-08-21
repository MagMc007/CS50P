from random import randint

def get_positive_int(prompt):
    while True:
        try:
            n = int(input(prompt))
            if n < 0:
                pass
            else:
                return n
        except ValueError:
            pass


def main():
    level=get_positive_int('Level: ')

    integer = randint(1, level)

    guess = get_positive_int("Guess: ")

    while True:
        if guess < 0:
            pass
        elif guess > integer:
            print("Too large!")
            break
        elif guess < integer:
            print("Too small!")
            break
        else:
            print("Just right!")
            break


if __name__ == "__main__":
    main()
