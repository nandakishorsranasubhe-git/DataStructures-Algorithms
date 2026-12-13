numbers = [2, 7, 11, 15]
target = 9

left, right = 0, len(numbers) - 1

while left < right:
    current_sum = numbers[left] + numbers[right]
    if current_sum == target:
        print(left, right)
        break
    elif current_sum > target:
        right -= 1
    else:
        left += 1
