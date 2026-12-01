from collections import Counter
import math

file_path = "../input.txt"

with open(file_path, 'r') as f:
    ids = [int(i) for i in f]
    freq = Counter(ids)
    bottom_three = [id for id, _ in freq.most_common()[-3:]]
    print(bottom_three)
    result = math.prod(bottom_three)
    print(result)
