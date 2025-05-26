# This program prompts the user for hours and rate per hour using input to compute gross pay.
# Hours worked over 40 are paid time and a half.

hrs = input("Enter Hours:")
rate = input("Enter Rate:")
try:
    r = float(rate)
    h = float(hrs)
    oth = h - 40
    otr = r * 1.5
    gotp = oth * otr
    if h <= 40:
        print(h * r)
    else:
        print(gotp + 40 * r)
except:
    print('Please enter a number.')
