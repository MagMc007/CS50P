grocery_list={}
count=0
while True:
    try:
        groceries=input().upper()
        count+=count
        grocery_list.update({count:groceries})

    except EOFError:
        break
    else:
        print(grocery_list)

