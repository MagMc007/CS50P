camel_case=input('camelCase:')
index=None
for i,char in enumerate(camel_case):
    if char.isupper():
        print(i)
        index=i
        break




