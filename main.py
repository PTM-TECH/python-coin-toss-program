import random

possible_outcomes = ("heads", "tails")

desired_outcome = "heads"
num_occurrences = 3

#initialize counters

total_tosses = 0
occurrences = 0


print("Welcome to Coin Tossing Game!")

#initialize the while loop

while occurrences < num_occurrences:
    #simulate coin tossing
    toss_result = random.choice(possible_outcomes)
    total_tosses += 1
    #check if the toss matches the desired outcome
    if toss_result == desired_outcome:
        occurrences += 1
# Display results
print("Total tosses: ", total_tosses )
print(desired_outcome, "occurred", occurrences, "times")
