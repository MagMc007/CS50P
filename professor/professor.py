from random import randint

def main():
    level=get_level()
    score=0
    while True:
        try:
            for _ in range(3):
                x,y = generate_integer(level)
                value=x+y
                result=int(input(f'{x} + {y} = '))

                if result==value:
                    score+=1
                else:
                    for _ in range(3):
                        print('EEE')
                        pass
                    print(value)
            break
        except ValueError:
            pass
    print(f"You got {score}")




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

    return x,y

if __name__=="__main__":
    main()
