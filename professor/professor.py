from random import randint

def main():
    level=get_level()
    score=0
    while True:
        try:
            for _ in range(3):

                integer = generate_integer(level)
                result=int(input(integer))

                if result==integer:
                    score+=1
                    
                else:
                    for _ in range(3):
                        print('EEE')
                        break
                    print(integer)
                break
        except ValueError:
            pass
    print(f"You got{score}")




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
    print(f'{x} + {y} = ')
    return x+y

if __name__=="__main__":
    main()
