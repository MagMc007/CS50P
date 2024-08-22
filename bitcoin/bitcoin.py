import requests
import sys

def main():
    try:
        if len(sys.argv)==2:
            n=float(sys.argv[1])
    except ValueError:
        sys.exit('Argument must be number')





