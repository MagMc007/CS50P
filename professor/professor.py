from random import randint

def main():
    level=get_level()
    score=
    while True:
        try:
            for _ in range(10):
                integer = generate_integer(level)
                result=int(input(integer))
                if result==integer:
                    continue
                else:
                    pass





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

def generate_integer(level):

    start=10**(level-1)
    end=10**level-1

    x=randint(start,end)
    y=randint(start,end)
    print(f'{x} + {y} =')
    return x+y

if __name__=="__main__":
    main()
