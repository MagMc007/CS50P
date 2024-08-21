from random

def main():
    get_level()
    print(generate_integer())

    score=0


def get_level():
    while True:
        try:
            n=int(input('Level: '))
            if n not in [1,2,3]:
                pass
            else:
                return
        except ValueError:
            pass

def generate_integer():
    lev=get_level()
    start=10**(lev-1)
    end=10**lev

    for _ in range (10):
        x=random.randint(start,end)
        y=random.randint(start,end)
        return f'{x} + {y} ='

main()
