import inflect


def main():
    name_list=[]
    while true:
        try:
            name=input('Name ')
            name_list.append(name)
            
        except EOFError:
            break
