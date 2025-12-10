import random

# Define calling relationships based on the facts
relationships = {
    2: [48, 16, 4],
    39: [41, 40, 7, 16, 28],
    49: [1, 46, 43, 13, 5, 37, 25],
    20: [42, 11, 6],
    41: [48, 39],
    7: [16, 28, 39],
    16: [28, 39, 7, 3, 6, 2],
    28: [39, 7, 16],
    17: [9],
    3: [6, 16, 5, 37, 25, 1],
    6: [16, 3, 11, 20, 33, 42],
    44: [37, 40],
    11: [6, 20],
    46: [49, 43, 13],
    43: [49, 46, 13],
    13: [49, 46, 43],
    8: [12],
    33: [6, 42],
    42: [6, 33, 20],
    4: [2, 48],
    48: [2, 4, 41]
}

def get_connected_numbers(start_num, depth=2):
    """Get numbers connected to start_num within given depth"""
    connected = set([start_num])
    current_level = set([start_num])
    
    for _ in range(depth):
        next_level = set()
        for num in current_level:
            if num in relationships:
                next_level.update(relationships[num])
        connected.update(next_level)
        current_level = next_level
    
    return list(connected)

def generate_number_set(size):
    """Generate a number set based on calling relationships"""
    # Start with a random number that has relationships
    start_nums = list(relationships.keys())
    start = random.choice(start_nums)
    
    # Get connected numbers
    connected = get_connected_numbers(start)
    
    # If we don't have enough connected numbers, add random ones
    while len(connected) < size:
        connected.append(random.randint(1, 49))
    
    # Remove duplicates and ensure within range
    connected = list(set(num for num in connected if 1 <= num <= 49))
    
    # Select required number of items
    if len(connected) >= size:
        result = random.sample(connected, size)
    else:
        result = connected + random.sample(range(1, 50), size - len(connected))
    
    return sorted(result)

# Generate 20 lines of 3-number sets
print("20 lines of 3-number sets:")
for i in range(20):
    numbers = generate_number_set(3)
    print(f"{i+1:2d}: {numbers[0]:2d}, {numbers[1]:2d}, {numbers[2]:2d}")

print("\n10 lines of 5-number sets:")
# Generate 10 lines of 5-number sets
for i in range(10):
    numbers = generate_number_set(5)
    print(f"{i+1:2d}: {numbers[0]:2d}, {numbers[1]:2d}, {numbers[2]:2d}, {numbers[3]:2d}, {numbers[4]:2d}")