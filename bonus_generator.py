import random
from collections import Counter

# Calling relationships (1-49)
calls = {
    2: [48, 16, 4], 39: [41, 40], 40: [41], 49: [1, 46, 43, 13], 20: [42], 1: [42],
    41: [48], 7: [16, 28, 39], 16: [28, 39, 7, 3, 6], 28: [39, 7, 16], 17: [9],
    3: [6, 16, 5, 37, 25, 1], 6: [16, 3, 11, 20, 33, 42], 44: [37, 40],
    11: [6, 20], 46: [49, 43, 13], 43: [49, 46, 13], 13: [49, 46, 43], 8: [12],
    33: [6, 42], 42: [6, 33, 20], 4: [2, 48], 48: [2, 4, 41]
}

# Given sets
given_sets = [
    [8,9,26,30,31], [15,16,22,30,32], [14,19,37,44,48], [1,7,8,15,20], [5,21,26,28,39],
    [10,15,26,31,41], [3,8,10,27,49], [3,29,35,39,42], [3,7,17,25,28], [5,7,9,18,20],
    [4,5,9,29,38], [1,12,16,41,50], [8,11,13,20,48], [5,9,16,20,32], [9,14,28,39,49],
    [2,3,5,20,41], [10,11,16,32,40], [1,7,14,18,20], [3,32,37,42,50], [11,18,26,29,38],
    [13,15,16,27,43], [11,20,21,37,50], [27,29,30,43,46], [16,30,37,38,39], [6,14,19,31,49],
    [6,14,19,28,41], [14,17,33,43,46], [1,17,23,32,48]
]

# Count frequency of numbers
freq = Counter()
for s in given_sets:
    freq.update(s)

# Find rare numbers (appear 3 times or less)
rare_nums = [n for n in range(1, 51) if freq[n] <= 3]

def get_related(num):
    related = [num]
    if num in calls:
        related.extend(calls[num])
    for k, v in calls.items():
        if num in v:
            related.append(k)
    return list(set(n for n in related if 1 <= n <= 50))

def generate_line():
    # Mix of strategies
    if random.random() < 0.4:  # Use rare numbers
        start = random.choice(rare_nums)
    else:  # Use calling relationships
        start = random.choice(list(calls.keys()))
    
    nums = get_related(start)
    
    # Add more numbers
    while len(set(nums)) < 5:
        if random.random() < 0.3:
            nums.append(random.choice(rare_nums))
        else:
            nums.append(random.randint(1, 50))
    
    # Get 5 unique numbers
    unique_nums = list(set(nums))[:5]
    while len(unique_nums) < 5:
        unique_nums.append(random.randint(1, 50))
    
    return sorted(unique_nums[:5])

print("4 lines of 5 numbers + bonus (1-20):")
for i in range(4):
    nums = generate_line()
    bonus = random.randint(1, 20)
    print(f"{i+1}: {nums[0]:2d}-{nums[1]:2d}-{nums[2]:2d}-{nums[3]:2d}-{nums[4]:2d} ({bonus})")