# lc.py counts how many times each letter of the alphabet appears in a given string.

import argparse

parser = argparse.ArgumentParser()
parser.add_argument('string')
parser.add_argument('letter')
args = parser.parse_args()

a = 0
b = 0
c = 0
d = 0
e = 0
f = 0
g = 0
h = 0
i = 0
j = 0
k = 0
l = 0
m = 0
n = 0
o = 0
p = 0
q = 0
r = 0
s = 0
t = 0
u = 0
v = 0
w = 0
x = 0
y = 0
z = 0

for letter in args.string:
    if letter == 'a' or letter == 'A':
        a = a + 1
    elif letter == 'b' or letter == 'B':
        b = b + 1
    elif letter == 'c' or letter == 'C':
        c = c + 1
    elif letter == 'd' or letter == 'D':
        d = d + 1
    elif letter == 'e' or letter == 'E':
        e = e + 1
    elif letter == 'f' or letter == 'F':
        f = f + 1
    elif letter == 'g' or letter == 'G':
        g = g + 1
    elif letter == 'h' or letter == 'H':
        h = h + 1
    elif letter == 'i' or letter == 'I':
        i = i + 1
    elif letter == 'j' or letter == 'J':
        j = j + 1
    elif letter == 'k' or letter == 'K':
        k = k + 1
    elif letter == 'l' or letter == 'L':
        l = l + 1
    elif letter == 'm' or letter == 'M':
        m = m + 1
    elif letter == 'n' or letter == 'N':
        n = n + 1
    elif letter == 'o' or letter == 'O':
        o = o + 1
    elif letter == 'p' or letter == 'P':
        p = p + 1
    elif letter == 'q' or letter == 'Q':
        q = q + 1
    elif letter == 'r' or letter == 'R':
        r = r + 1
    elif letter == 's' or letter == 'S':
        s = s + 1
    elif letter == 't' or letter == 'T':
        t = t + 1
    elif letter == 'u' or letter == 'U':
        u = u + 1
    elif letter == 'v' or letter == 'V':
        v = v + 1
    elif letter == 'w' or letter == 'W':
        w = w + 1
    elif letter == 'x' or letter == 'X':
        x = x + 1
    elif letter == 'y' or letter == 'Y':
        y = y + 1
    elif letter == 'z' or letter == 'Z':
        z = z + 1
    else:
        print('lol')

if args.letter == 'a' or args.letter == 'A':
    print(f"{a}")
elif args.letter == 'b' or args.letter == 'B':
    print(f"{b}")
elif args.letter == 'c' or args.letter == 'C':
    print(f"{c}")
elif args.letter == 'd' or args.letter == 'D':
    print(f"{d}")
elif args.letter == 'e' or args.letter == 'E':
    print(f"{e}")
elif args.letter == 'f' or args.letter == 'F':
    print(f"{f}")
elif args.letter == 'g' or args.letter == 'G':
    print(f"{g}")
elif args.letter == 'h' or args.letter == 'H':
    print(f"{h}")
elif args.letter == 'i' or args.letter == 'I':
    print(f"{i}")
elif args.letter == 'j' or args.letter == 'J':
    print(f"{j}")
elif args.letter == 'k' or args.letter == 'K':
    print(f"{k}")
elif args.letter == 'l' or args.letter == 'L':
    print(f"{l}")
elif args.letter == 'm' or args.letter == 'M':
    print(f"{m}")
elif args.letter == 'n' or args.letter == 'N':
    print(f"{n}")
elif args.letter == 'o' or args.letter == 'O':
    print(f"{o}")
elif args.letter == 'p' or args.letter == 'P':
    print(f"{p}")
elif args.letter == 'q' or args.letter == 'Q':
    print(f"{q}")
elif args.letter == 'r' or args.letter == 'R':
    print(f"{r}")
elif args.letter == 's' or args.letter == 'S':
    print(f"{s}")
elif args.letter == 't' or args.letter == 'T':
    print(f"{t}")
elif args.letter == 'u' or args.letter == 'U':
    print(f"{u}")
elif args.letter == 'v' or args.letter == 'V':
    print(f"{v}")
elif args.letter == 'w' or args.letter == 'W':
    print(f"{w}")
elif args.letter == 'x' or args.letter == 'X':
    print(f"{x}")
elif args.letter == 'y' or args.letter == 'Y':
    print(f"{y}")
elif args.letter == 'z' or args.letter == 'Z':
    print(f"{z}")
else:
    print('0')
