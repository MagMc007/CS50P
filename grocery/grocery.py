grocery_list={}
while True:
    try:
        groceries=input().upper().strip()
        
        grocery_list.update({count:groceries})
        for item in grocery_list:


    except KeyError:
        pass

    except EOFError:
        break

print(grocery_list)

