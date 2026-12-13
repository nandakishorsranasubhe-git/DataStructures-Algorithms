nums = [10, 20, 30, 40, 50]

left, right = 0, len(nums) - 1

while left < right:
    nums[left], nums[right] = nums[right], nums[left]
    left += 1
    right -= 1

print(nums)
