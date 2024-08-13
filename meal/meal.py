def main():
    time=input('what time it it? ').split(':')
    converted = convert(time)
    if 7.0<=converted<=8.0:
        print ('breakfast time')
    elif 12.0<=converted<=13.0:
        print ('lunch time')
    elif 18.0<=converted<=19.0:
        print ('dinner time')
    else:
        print ()

def convert(time):
    return float(time[0])+(float(time[1]))/100


if __name__ == "__main__":
    main()
