def rotate_array(nums, k):
    n = len(nums)

    if n == 0:
        return nums

    k = k % n

    def reverse(left, right):
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

    reverse(0, n - 1)
    reverse(0, k - 1)
    reverse(k, n - 1)

    return nums


# Test cases
print(rotate_array([1, 2, 3, 4, 5], 2))
print(rotate_array([1, 2, 3, 4, 5], 3))
print(rotate_array([1, 2, 3], 0))
print(rotate_array([], 2))
print(rotate_array([1, 2], 5))
