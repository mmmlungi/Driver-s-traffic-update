import random

# Calling relationships
calls = {
    2: [48, 16, 4], 39: [41, 40], 40: [41], 49: [1, 46, 43, 13], 20: [42], 1: [42],
    41: [48], 7: [16, 28, 39], 16: [28, 39, 7, 3, 6], 28: [39, 7, 16], 17: [9],
    3: [6, 16, 5, 37, 25, 1], 6: [16, 3, 11, 20, 33, 42], 44: [37, 40],
    11: [6, 20], 46: [49, 43, 13], 43: [49, 46, 13], 13: [49, 46, 43], 8: [12],
    33: [6, 42], 42: [6, 33, 20], 4: [2, 48], 48: [2, 4, 41]
}

# Extract numbers from provided sets
provided = [
    [2,6,16,31,37,44,49], [1,3,19,23,38,43,6], [8,10,21,34,35,43,30], [3,5,15,19,26,49,40],
    [4,7,30,32,41,44,20], [3,4,16,24,36,40,37], [2,16,19,31,32,44,48], [7,15,16,18,22,28,30],
    [10,21,28,38,41,48,45], [3,9,12,35,44,47,28], [17,24,31,40,43,45,46], [1,2,10,18,25,33,4],
    [14,19,24,27,41,48,39], [3,6,19,22,31,34,47], [19,25,31,32,41,44,28], [11,18,30,32,42,47,28],
    [4,5,8,9,18,29,42], [8,12,15,17,25,49,1], [3,10,13,16,22,28,23], [7,23,30,42,48,49,40]
]

def get_related(num):
    related = [num]
    if num in calls:
        related.extend(calls[num])
    for k, v in calls.items():
        if num in v:
            related.append(k)
    return list(set(related))

def generate_set(size):
    all_nums = set()
    for p in provided:
        all_nums.update(p)
    
    if random.random() < 0.7:
        start = random.choice(list(all_nums))
    else:
        start = random.randint(1, 49)
    
    result = get_related(start)
    
    while len(set(result)) < size:
        if random.random() < 0.5:
            result.append(random.choice(list(all_nums)))
        else:
            result.append(random.randint(1, 49))
    
    unique_result = list(set(result))
    if len(unique_result) >= size:
        return sorted(random.sample(unique_result, size))
    else:
        while len(unique_result) < size:
            unique_result.append(random.randint(1, 49))
            return sorted(list(set(unique_result))[:size])

print("20 lines of 3-number sets:")
for i in range(20):
    nums = generate_set(3)
    while len(nums) < 3:
        nums.append(random.randint(1, 49))
    nums = sorted(list(set(nums))[:3])
    print(f"{i+1:2d}: {nums[0]:2d}, {nums[1]:2d}, {nums[2]:2d}")

print("\n10 lines of 5-number sets:")
for i in range(10):
    nums = generate_set(5)
    while len(nums) < 5:
        nums.append(random.randint(1, 49))
    nums = sorted(list(set(nums))[:5])
    print(f"{i+1:2d}: {nums[0]:2d}, {nums[1]:2d}, {nums[2]:2d}, {nums[3]:2d}, {nums[4]:2d}")