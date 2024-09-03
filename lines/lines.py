import sys

line_count=0

with open(sys.argv[1]) as file:
    if len(sys.argv)==2:
        continue
    elif len(sys.argv)<2:
        sys.exit("Too few command-line arguments")
    else:
        sys.exit("Too many command-line arguments")
    
    for line in file:
        if


