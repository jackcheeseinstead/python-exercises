# reads plaintext data and stores each word as a key in a dictionary.

import argparse

parser = argparse.ArgumentParser()
parser.add_argument('file')
parser.add_argument('word')
parser.add_argument('-v', '--verbose', action='store_true')
args = parser.parse_args()

fileHandle = open(args.file)
file = fileHandle.read()
t = file.split()
count = 0
dictionary = dict()
dictionary[file] = True
while count < len(t):
    for word in t:
        dictionary[word] = True
        count = count + 1
if args.verbose == True:
    print(f"opening {fileHandle}")
    print(t)
    print(dictionary)
print(args.word in dictionary)
