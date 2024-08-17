grocery_list={}
while True:
    try:
        groceries=input().upper().strip()
        if groceries in grocery_list:
            grocery_list[groceries]+=1
        else:
            grocery_list[groceries]=1

    except KeyError:
        pass

    except EOFError:
        break
    else:
        for groceries in grocery_list:
            print(f'{grocery_list[groceries]},{groceries}')


