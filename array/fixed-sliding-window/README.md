# Fixed Sliding Window

## P6. Maximum Sum Subarray of Size K

**Technique:** Compute the sum of the first window of size `k`. Slide one position at a time by subtracting the element leaving the window and adding the new element entering it. Track the largest window sum.

[Solution](maximum-sum-subarray-size-k.py)

## P7. Maximum Average Subarray I (LC 643)

**Technique:** Keep a running sum for a fixed-size window. After each slide, divide the sum by `k` and track the maximum average. Since every window has the same length, tracking the maximum sum would also identify the maximum average.

[Solution](maximum-average-subarray-i.py)
