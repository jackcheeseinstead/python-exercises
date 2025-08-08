# lilc.py prints how many times a letter appears in a string using a list
# with 26 elements and the function `ord()` to convert the characters
# into a number used to index into the list.

import argparse
import time

#def verbosity():
#    print(f"Setting alphabet to: {alphabet}")
#    time.sleep(3)

#def main():
parser = argparse.ArgumentParser()
parser.add_argument('-verbose', '-v', action='store_true')
parser.add_argument('stringInput')
parser.add_argument('letter')
args = parser.parse_args()

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

for character in args.stringInput:
    codePoint = ord(character)
    print(codePoint)

if args.verbose:
    print(f"Setting alphabet to: {alphabet}")
    time.sleep(1)
    print(f"Converting {args.stringInput} to Unicode code point {ord(character)}")

#main
