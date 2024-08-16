grocery_list={}
count=1
while True:
    try:
        groceries=input().upper()
        count+=count
        grocery_list.update({count:groceries})
        for item in grocery_list:
            

    except KeyError:
        pass

    except EOFError:
        break

print(grocery_list)

