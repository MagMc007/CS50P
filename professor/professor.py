from random import randint

def main():
    level=get_level()
    score=0
    trials=0
    while True:
        try:
            for _ in range(3):
                x,y = generate_integer(level)
                value=x+y
                result=int(input(f'{x} + {y} = '))

                if result==value:
                    score+=1
                else:
                    raise ValueError
            break
        except ValueError:
             for _ in range(3):
                print('EEE')
                pass
             print(value)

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

    if level==1:
        x=randint(0,9)
        y=randint(0,9)
    elif level==2:
        x=randint(10,99)
        y=randint(10,99)
    else:
        x=randint(100,999)
        y=randint(100,999)
    return x,y




if __name__=="__main__":
    main()
