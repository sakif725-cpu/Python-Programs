
from itertools import permutations
from math import factorial
from collections import Counter
import time

word = input("Enter a word: ").upper()

# Count repeated letters
frequency = Counter(word)

# Calculate total unique arrangements
total = factorial(len(word))

for count in frequency.values():
    total //= factorial(count)

print("\nLetter frequencies:", frequency)
print("Total unique arrangements:", total)

# Generate unique arrangements
all_words = sorted(set(permutations(word)))

print("\nAll unique arrangements:\n")

for i, arrangement in enumerate(all_words, 1):
    print(f"{i}. {''.join(arrangement)}")
    time.sleep(1)

print("\nTotal printed:", len(all_words))
