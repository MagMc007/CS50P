import inflect

p=inflect.engine()

def main():
    name_list=[]
    while True:
        try:
            name=input('Name: ').capitalize().strip()
            name_list.append(name)

        except (EOFError,IndexError):
            break
        
    print('/n')
    if len(name_list)==0:
        raise IndexError
    elif len(name_list)>1:
        result=p.join(name_list[:-1]) + ', and '+name_list[-1]

    else:
        result=name_list[0]

    print('Adieu, adieu, to '+ result)

if __name__=="__main__":
    main()

