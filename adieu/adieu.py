import inflect

p=inflect.engine()

def main():
    name_list=[]

    while True:
        try:
            name=input('Name: ').capitalize().strip()
            name_list.append(name)

        except EOFError:
            break

    print('/n')

    if len(name_list)>1:
        result=p.join(name_list[:])

    elif len(name_list)==1:
        result=name_list[0]
    else:
        result=None

    print(f'Adieu, adieu, to {result}')

if __name__=="__main__":
    main()

