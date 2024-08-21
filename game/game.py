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

    while True:
        guess = get_positive_int("Guess: ")
        
        if guess < 0:
            pass
        elif guess > integer:
            print("Too large!")
        elif guess < integer:
            print("Too small!")
        else:
            print("Just right!")
            break


if __name__ == "__main__":
    main()
