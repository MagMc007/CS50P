from random import randint

def main():
    get_level()
    print(generate_integer())

    score=0


def get_level():
    while True:
        try:
            level = int(input("Enter a level (1, 2, or 3): "))
            if level in [1, 2, 3]:
                return level
            else:
                print("Invalid input. Please enter 1, 2, or 3.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def generate_integer():
    lev=get_level()
    start=10**(lev-1)
    end=10**lev-1

    for _ in range (10):
        x=randint(start,end)
        y=randint(start,end)
        return f'{x} + {y} ='

main()
