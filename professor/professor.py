from random import randint

def main():
    generate_integer(get_level())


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

    score=0

    while True:
        try:
            for _ in range(3):
                trials=0
                value=x+y

                result=int(input(f'{x} + {y} = '))

                if result==value:
                    score+=1
                    

                elif result!=value and trials!=3:
                    print('EEE')
                    trials+=1

                else:
                    print(value)
                    break

        except ValueError:
            pass


    print(f"You got {score}")







if __name__=="__main__":
    main()
