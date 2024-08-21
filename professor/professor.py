from random import randint

def main():
    get_level()
    #generate_integer()

    score=0


def get_level():
    while True:
        try:
            n=int(input('Level: '))
            if n in [1,2,3]:
                return n
            else:
                pass

        except ValueError:
            pass

def generate_integer():
    lev=get_level()
    start=10**(lev-1)
    end=10**lev-1

    for _ in range(10):
        x=randint(start,end)
        y=randint(start,end)
        print(f'{x} + {y} =')
    return

main()
