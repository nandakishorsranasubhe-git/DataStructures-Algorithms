# Array Patterns

Learning checklist for array problems, organized by pattern. Problems are kept in the same order as the study plan. Add each solution in its pattern folder and record the approach, key insight, and complexity here as it is learned.

**Progress:** 11 of 34 completed previously; all previously solved problems will be revisited.

## 1. Two Pointers — 5 problems

**Previously solved: 5/5**

1. [Two Sum II – Input Array Is Sorted (LC 167)](#1-two-sum-ii--input-array-is-sorted-lc-167)
2. [Reverse Array](#2-reverse-array)
3. [Remove Duplicates from Sorted Array (LC 26)]()
4. [Move Zeroes (LC 283)]()
5. [Container With Most Water (LC 11)]()

## 2. Fixed Sliding Window — 4 problems

**Previously solved: 4/4**

6. [Maximum Sum Subarray of Size K](../fixed-sliding-window/)
7. [Maximum Average Subarray I (LC 643)](../fixed-sliding-window/)
8. [Maximum Number of Vowels in a Substring (LC 1456)](../fixed-sliding-window/)
9. [Find All Anagrams in a String (LC 438)](../fixed-sliding-window/)

## 3. Variable Sliding Window — 4 problems

**Previously solved: 3/4**

10. [Minimum Size Subarray Sum (LC 209)](../variable-sliding-window/)
11. [Longest Substring Without Repeating Characters (LC 3)](../variable-sliding-window/)
12. [Longest Repeating Character Replacement (LC 424)](../variable-sliding-window/)
13. [Fruit Into Baskets (LC 904)](../variable-sliding-window/) — **Next problem; not solved yet.**

## 4. Prefix Sum — 4 problems

**Progress: Not started**

14. [Running Sum of 1D Array (LC 1480)](../prefix-sum/)
15. [Range Sum Query – Immutable (LC 303)](../prefix-sum/)
16. [Find Pivot Index (LC 724)](../prefix-sum/)
17. [Subarray Sum Equals K (LC 560)](../prefix-sum/)

## 5. Hashing / Frequency Map — 5 problems

**Progress: Not started**

18. [Two Sum – Unsorted Array (LC 1)](../hashing-frequency-map/)
19. [Contains Duplicate (LC 217)](../hashing-frequency-map/)
20. [Majority Element (LC 169)](../hashing-frequency-map/)
21. [Top K Frequent Elements (LC 347)](../hashing-frequency-map/)
22. [Longest Consecutive Sequence (LC 128)](../hashing-frequency-map/)

## 6. Kadane's Algorithm — 2 problems

**Progress: Not started**

23. [Maximum Subarray (LC 53)](../kadanes-algorithm/)
24. [Maximum Product Subarray (LC 152)](../kadanes-algorithm/)

## 7. Sorting-Based — 3 problems

**Progress: Not started**

25. [Merge Intervals (LC 56)](../sorting-based/)
26. [Insert Interval (LC 57)](../sorting-based/)
27. [Sort Colors (LC 75)](../sorting-based/)

## 8. Binary Search Patterns — 4 problems

**Progress: Not started**

28. [Binary Search (LC 704)](../binary-search-patterns/)
29. [Search Insert Position (LC 35)](../binary-search-patterns/)
30. [Find Minimum in Rotated Sorted Array (LC 153)](../binary-search-patterns/)
31. [Search in Rotated Sorted Array (LC 33)](../binary-search-patterns/)

## 9. Monotonic Stack — 3 problems

**Progress: Not started**

32. [Daily Temperatures (LC 739)](../monotonic-stack/)
33. [Next Greater Element I (LC 496)](../monotonic-stack/)
34. [Largest Rectangle in Histogram (LC 84)](../monotonic-stack/)

---

## Notes for each solution

For each problem, capture the solution code in its pattern folder and add a short note here with:

- **Pattern / approach**
- **Key insight**
- **Time and space complexity**
- **Status:** not started, revisiting, or completed

## Two Pointers problem notes

### 1. Two Sum II – Input Array Is Sorted (LC 167)

- **Pattern / approach:** Two pointers, starting at the first and last elements.
- **Key insight:** Because the numbers are sorted, a sum that is too large means move `right` left; a sum that is too small means move `left` right.
- **Example:** `numbers = [2, 7, 11, 15]`, `target = 9` gives indices `0` and `1` (or positions `1` and `2` in the LeetCode version).
- **Time and space complexity:** O(n) time and O(1) extra space.
- **Status:** Revisiting.

Your code is saved in [two-sum-ii.py](two-sum-ii.py). It prints zero-based indices. The outer `for` loop is unnecessary; the pointers can advance in a `while left < right` loop.

