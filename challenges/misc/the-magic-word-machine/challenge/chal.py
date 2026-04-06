import math

PASSWORD = "ASCII"
LENGTH = 5

LENGTH_MAX_POINTS = 40
GUESS_MAX_POINTS = 60

# Closer to 0 = greater penalty
GUESS_PENALTY = 0.8
LETTER_PENALTY = 0.95

def main():
	print("====!\"#$%&'()*+,-./0====")
	print("=THE MAGIC WORD MACHINE=")
	print("====!\"#$%&'()*+,-./0====")
	print()

	while True:
		try:
			guess = input("What's the magic word? ")
		except EOFError:
			break

		if PASSWORD == guess:
			print("disorientation{U+1F389}")
			break

		# 40 points for getting length correct
		# 60 points for getting password correct
		score = 0.0

		score_per_letter = GUESS_MAX_POINTS / LENGTH

		for i in range(min(LENGTH, len(guess))):
			# Maximum points for correct guess
			if PASSWORD[i] == guess[i]:
				score += score_per_letter
			# Incorrect guesses are based on closeness in UTF-8 character order
			else:
				difference = abs(ord(PASSWORD[i]) - ord(guess[i]))
				# Reduce score_by_letter by 1 so that the correct letter always gives highest points
				# Increments of difference reduce the score multiplicatively by the letter penalty
				letter_score = (score_per_letter - 1) * math.pow(LETTER_PENALTY, difference)
				score += letter_score

		# Adds to score proportionally if guess is too short
		if len(guess) < LENGTH:
			under_length_score = len(guess) * (LENGTH_MAX_POINTS / LENGTH)
			score += under_length_score
		# Max points applied to guesses of the correct length or greater
		else:
			score += LENGTH_MAX_POINTS
		# Multiplicative penalty for each character over the password length
		if len(guess) > LENGTH:
			over_length_penalty = math.pow(GUESS_PENALTY, (len(guess) - LENGTH))
			# Penalty reduces the entire score, not just the portion for length
			score *= over_length_penalty

		score = round(score)

		print(f"'{guess}' is {score}% correct", end="\n\n")

if __name__ == "__main__":
	main()
