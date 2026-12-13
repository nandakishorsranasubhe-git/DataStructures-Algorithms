nums = [1, 1, 2, 2, 3, 4, 4]

left = 0
right = 1

while right < len(nums):
    if nums[left] != nums[right]:
        left += 1
        nums[left] = nums[right]
    right += 1

print(nums[:left + 1])
