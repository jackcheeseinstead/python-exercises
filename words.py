# reads plaintext data and stores each word as a key in a dictionary.

import argparse

parser = argparse.ArgumentParser()
parser.add_argument('file')
parser.add_argument('word')
parser.add_argument('-v', '--verbose', action='store_true')
args = parser.parse_args()

with open(args.file) as f:
    if args.verbose:
        print(f"Opening {f}...")
    text = f.read()
    t = text.split()
    dictionary = dict()
    for word in t:
        dictionary[word] = True
        if args.verbose:
            print(f"Adding {word} to dictionary...")
    if args.word in dictionary:
        print(f"{args.word} is in the dictionary.")
    else:
        print(f"{args.word} is not in the dictionary.")
