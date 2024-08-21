from random import randint

def main():
    result=int(input(generate_integer()))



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

    for _ in range(10):
        x=randint(start,end)
        y=randint(start,end)
        return f'{x} + {y} ='


main()
