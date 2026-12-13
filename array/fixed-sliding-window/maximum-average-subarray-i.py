nums = [1, 12, -5, -6, 50, 3]
k = 4

window_sum = 0

for i in range(k):
    window_sum += nums[i]

max_average = window_sum / k

for i in range(k, len(nums)):
    window_sum = window_sum - nums[i - k] + nums[i]
    current_average = window_sum / k
    max_average = max(current_average, max_average)

print(max_average)
