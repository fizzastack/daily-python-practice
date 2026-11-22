numbers = list(map(int, input("Enter numbers: ").split()))

result = []

for num in numbers:
    if num != 0:
        result.append(num)

zero_count = len(numbers) - len(result)

result.extend([0] * zero_count)

print("Result:", result)
