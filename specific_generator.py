import random

# Calling relationships
calls = {
    2: [48, 16, 4], 39: [41, 40], 40: [41], 49: [1, 46, 43, 13], 20: [42], 1: [42],
    41: [48], 7: [16, 28, 39], 16: [28, 39, 7, 3, 6], 28: [39, 7, 16], 17: [9],
    3: [6, 16, 5, 37, 25, 1], 6: [16, 3, 11, 20, 33, 42], 44: [37, 40],
    11: [6, 20], 46: [49, 43, 13], 43: [49, 46, 13], 13: [49, 46, 43], 8: [12],
    33: [6, 42], 42: [6, 33, 20], 4: [2, 48], 48: [2, 4, 41]
}

# Given numbers
set1 = [8, 11, 15, 30, 38, 48, 1]
set2 = [11, 18, 20, 28, 35, 43, 10]
all_given = set1 + set2

def get_called(num):
    related = [num]
    if num in calls:
        related.extend(calls[num])
    for k, v in calls.items():
        if num in v:
            related.append(k)
    return [n for n in set(related) if 1 <= n <= 49]

def generate_line():
    # Start with a number from given sets
    start = random.choice(all_given)
    nums = get_called(start)
    
    # Add more from given numbers
    for _ in range(3):
        nums.append(random.choice(all_given))
    
    # Fill remaining with related numbers or random
    while len(set(nums)) < 5:
        if random.random() < 0.6:
            nums.append(random.choice(all_given))
        else:
            nums.append(random.randint(1, 49))
    
    return sorted(list(set(nums))[:5])

print("5 lines of 5 numbers (1-49):")
for i in range(5):
    nums = generate_line()
    print(f"{i+1}: {nums[0]:2d}, {nums[1]:2d}, {nums[2]:2d}, {nums[3]:2d}, {nums[4]:2d}")