def main():
    time=input('what time it it? ').split(':')
    print(convert(time))

def convert(time):
    converted=float(time[0])+(float(time[1]))/100
    if 7.0<=converted<=8.0:
        return 'breakfast time'
    elif 12.0<=converted<=13.0:
        return 'lunch time'
    elif 18.0<=converted<=19.0:
        return 'dinner time'
    print(convert(time))
if __name__ == "__main__":
    main()
