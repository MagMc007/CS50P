import random

def main():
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
    #for _ in range (10):
    #    x=random.randint(1,)

get_level()
