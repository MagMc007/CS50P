import inflect


def main():
    name_list=[]
    while true:
        try:
            name=input('Name ')
            name_list.append(name)

        except EOFError:
            break
    if len(name_list)>1:

        result=','.join(name_list[:-1]) + ',and'+name_list[-1]
    elif len(name_list==1):
        result=namelist[1]
    print('Adieu, adieu,to'+ result)
