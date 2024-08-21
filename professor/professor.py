import random

def main():
    get_level()
    print(generate_integer())

    score=0


def get_level():
    while True:
        try:
            n=int(input('level'))
            if n not in [1,2,3]:
                pass
            else:
                return n
        except ValueError:
            pass

def generate_integer():
    lev=get_level()

    for _ in range (10):
        x=random.randint(10**(lev-1),10**lev)
        y=random.randint(10**(lev-1),10**lev)
        return f'{x} + {y} ='

main()
