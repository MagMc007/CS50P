import random

def main():
    while True:
        try:
            n = int(input('Level: '))
            

    integer=random.randint(1,n)
    guess=int(input('Guess: '))
    if guess>integer:
        print('Too large!')
    elif guess<integer:
        print('Too small!')
    else:
        print('Just right!')

if __name__=="__main__":
    main()







