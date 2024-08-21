import inflect

p=inflect.engine()

def main():
    name_list=[]

    while True:
        try:
            name=input('Name: ').capitalize().strip()
            if name:
                name_list.append(name)
        except EOFError:
            break

    print('/n')

    if name_list:
        result=p.join(name_list[:])
        print(f'Adieu, adieu, to {result}')

    else:
        print('no name entered')

if __name__=="__main__":
    main()

