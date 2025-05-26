# This program prompts the user for hours and rate per hour using input to compute gross pay.
# Hours worked over 40 are paid time and a half.



def computepay(hours,rate):
    r = float(rate)
    h = float(hours)
    oth = h - 40
    otr = r * 1.5
    gotp = oth * otr
    if h <= 40:
        print("Pay: ", h * r)
    else:
        print("Pay: ", gotp + 40 * r)
        
hours = input("Enter Hours:")
rate = input("Enter Rate:")

try:
    computepay(hours,rate)
except:
    print('Please enter a number.')
