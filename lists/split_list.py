cities = ['Pune', 'Mumbai', 'Delhi', 'Hyderabad']

split_point = len(cities) // 2

first_half = cities[:split_point]
second_half = cities[split_point:]

print("First half:", first_half)
print("Second half:", second_half)

split_city = " ||  ".join(cities)
print(split_city)


def split_list(data_list, chunk_size):
    # This will store all the smaller lists
    chunks = []
    for i in range(0, len(data_list), chunk_size):
        chunks.append(data_list[i:i + chunk_size])
    return chunks

my_list = list(range(1, 11))  # 10 numbers
print("Original List:", my_list)

small_lists = split_list(my_list, 3)  # Split into groups of 3
print("Split Lists:", small_lists)