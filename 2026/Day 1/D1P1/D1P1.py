from collections import Counter
import math

file_path = "../input.txt"

with open(file_path, 'r') as f:
    ids = [int(i) for i in f]
    freq = Counter(ids)
    top_three = [id for id, _ in freq.most_common(3)]
    result = math.prod(top_three)
    print(result)


