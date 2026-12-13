nums = [1, 12, -5, -6, 50, 3]
k = 4

window_sum = 0

for i in range(k):
    window_sum += nums[i]

max_sum = window_sum

for i in range(k, len(nums)):
    window_sum = window_sum - nums[i - k] + nums[i]
    max_sum = max(window_sum, max_sum)

max_average = max_sum / k

print(max_average)
