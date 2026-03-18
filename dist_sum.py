

n = int(input("Enter number of elements: "))
total_distance = 0
numbers = []
for i in range(n):
    val = int(input(f"Enter value {i+1}: "))
    numbers.append(val)
for j in range(len(numbers) - 1):
    total_distance += abs(numbers[j] - numbers[j+1])
print(f"List: {numbers}")
print(f"Total distance between adjacent items: {total_distance}")
