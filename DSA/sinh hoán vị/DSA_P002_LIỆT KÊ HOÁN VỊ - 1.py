from itertools import permutations

n = int(input())
for i, p in enumerate(permutations(range(1, n + 1)), 1):
    print(f"{i}:", ' '.join(map(str, p)))