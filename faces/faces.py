def convert(feeling1):
    feeling1= feeling1.replace(':)','😀')
    feeling1=feeling1.replace(':(','🙁')
    return feeling1


def main():
    feeling2=input()
    return convert(feeling2)
print(main())


