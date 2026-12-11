
def two_sum(nums, target):
    seen = {}

    for i, num in enumerate(nums):
        difference = target - num

        if difference in seen:
            return [seen[difference], i]

        seen[num] = i

    return []


nums = [2, 7, 11, 15]
target = 9

result = two_sum(nums, target)

print("Indices:", result)
