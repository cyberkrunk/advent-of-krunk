from collections import Counter
import os

os.system("clear")

id_list = []

with open("day-01-input.txt", "r") as file:
    for line in file.readlines():
        id_list.append((line.strip()))

print(f"The size of the input list is {len(id_list)} lines long")

c = Counter(id_list)
most_common = c.most_common(3)
print(f"The most common IDs are {most_common}")

product_most = 1
for pair in most_common:
    product_most *= int(pair[0])

print(f"The product of the most common IDs is { product_most }")

least_common = c.most_common()[:-4:-1]
print(f"The least common IDs are {least_common}")

product_least = 1
for pair in least_common:
    product_least *= int(pair[0])

print(f"The product of the least common IDs is { product_least }")
