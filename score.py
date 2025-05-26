# This program prompts the user for a score between 0.0 and 1.0.
# Then prints the relevant grade.


def computegrade(score):
    score = float(score)

    if score > 1.0 or score < 0.0:
	    print('ERROR: score is out of range')
    elif score >= 0.9 and score < 1.0:
    	print('A')
    elif score >= 0.8 and score < 0.9:
    	print('B')
    elif score >= 0.7 and score < 0.8:
    	print('C')
    elif score >= 0.6 and score < 0.7:
    	print('D')
    elif score < 0.6 and score >= 0.0:
    	print('F')
    else:
    	print('ERROR: invalid score')

score = input("Enter Score: ")

computegrade(score)
