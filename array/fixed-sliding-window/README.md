# Fixed Sliding Window

## P6. Maximum Sum Subarray of Size K

**Technique:** Compute the sum of the first window of size `k`. Slide one position at a time by subtracting the element leaving the window and adding the new element entering it. Track the largest window sum.

[Solution](maximum-sum-subarray-size-k.py)

## P7. Maximum Average Subarray I (LC 643)

**Technique:** Track the maximum sum among all fixed-size windows, then divide that sum by `k` to get the maximum average.

[Solution](maximum-average-subarray-i.py)

## P8. Maximum Number of Vowels in a Substring (LC 1456)

**Technique:** Count vowels in the first window. For each slide, subtract the outgoing character if it is a vowel, add the incoming character if it is a vowel, and track the largest vowel count.

[Solution](maximum-number-of-vowels-in-substring.py)
