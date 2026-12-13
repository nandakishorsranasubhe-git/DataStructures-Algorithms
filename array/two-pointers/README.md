# Two Pointers

## P1. Two Sum II – Input Array Is Sorted (LC 167)

**Technique:** Start one pointer at each end of the sorted array. If their sum is too large, move the right pointer left; if too small, move the left pointer right. Stop when the target is found.

[Solution](two-sum-ii.py)

## P2. Reverse Array

**Technique:** Start one pointer at each end, swap the values, and move both pointers inward until they meet.

[Solution](reverse-array.py)

## P3. Remove Duplicates from Sorted Array (LC 26)

**Technique:** Use `left` as the index of the last unique value and `right` to scan ahead. When `right` finds a new value, advance `left` and copy that value into the next unique position. The first `left + 1` elements are the unique values.

[Solution](remove-duplicates-from-sorted-array.py)

## P4. Move Zeroes (LC 283)

**Technique:** Use `right` to scan the array and `left` to track the next position for a nonzero value. Swap each nonzero value into that position; this moves all zeroes to the end while preserving nonzero order.

[Solution](move-zeroes.py)
