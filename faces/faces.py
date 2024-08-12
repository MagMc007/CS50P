def convert(feeling1):
    feeling1=input()
    feeling1= feeling1.replace(':)','😀')
    feeling1=feeling1.replace(':(','🙁')
    return feeling1


def main(feeling2):
    feeling2=input()
    convert(feeling2)
main(feeling2)


