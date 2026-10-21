"""
LC 88 — Merge Sorted Array  [Easy]
https://leetcode.com/problems/merge-sorted-array/

Wg treści LC: funkcja nic nie zwraca — wynik ma się znaleźć w nums1 (in-place).
len(nums1) == m + n; ostatnie n pozycji nums1 to zera-wypełniacze.
Sprawdzana jest zawartość nums1 po wywołaniu.
"""
from tkinter import W
from typing import List


class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        reader_1 = m - 1
        reader_2 = n - 1
        writer = m + n - 1
        while reader_2 >= 0:
            if reader_1 >= 0 and nums1[reader_1] >= nums2[reader_2]:
                nums1[writer] = nums1[reader_1]
                reader_1 -= 1
            else:
                nums1[writer] = nums2[reader_2]
                reader_2 -= 1
            writer -= 1



CASES = [
    # (args, expected_nums1) — porównujemy nums1 PO wywołaniu
    (([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3), [1, 2, 2, 3, 5, 6]),
    (([1], 1, [], 0), [1]),
    (([0], 0, [1], 1), [1]),
    (([2, 2, 0, 0], 2, [2, 2], 2), [2, 2, 2, 2]),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        nums1, m, nums2, n = list(args[0]), args[1], list(args[2]), args[3]
        try:
            s.merge(nums1, m, nums2, n)
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if nums1 == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got nums1={nums1!r}  expected={expected!r}  args={args!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
