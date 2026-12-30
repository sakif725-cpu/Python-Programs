
from itertools import permutations

word = "CLIENT"

# Generate all possible arrangements
all_words = permutations(word)

count = 0

print("All possible arrangements of CLIENT:\n")

for arrangement in all_words:
    result = ''.join(arrangement)
    count += 1
    print(f"{count}. {result}")

print("\nTotal arrangements:", count)
