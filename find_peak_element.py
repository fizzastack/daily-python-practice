def find_peak(nums):
    left = 0
    right = len(nums) - 1

    while left < right:
        mid = (left + right) // 2

        if nums[mid] < nums[mid + 1]:
            left = mid + 1
        else:
            right = mid

    return left


# Test cases
print(find_peak([1, 2, 3, 1]))
print(find_peak([1, 2, 1, 3, 5, 6, 4]))
print(find_peak([5, 4, 3, 2, 1]))
print(find_peak([1]))
print(find_peak([1, 3, 2]))
