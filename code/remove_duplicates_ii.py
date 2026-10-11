"""
LC 80 — Remove Duplicates from Sorted Array II  [Medium]
https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/

Wg treści LC: modyfikuj nums w miejscu (in-place), O(1) dodatkowej pamięci.
Funkcja zwraca k; sprawdzane jest k ORAZ pierwsze k elementów nums.
Elementy za pozycją k nie mają znaczenia.
"""
from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        write_position = 0
        for i in range(len(nums)):
            if i < 2:
                write_position += 1
            elif nums[i] != nums[write_position-2]:
                nums[i], nums[write_position] = nums[write_position], nums[i]
                write_position += 1
        return write_position











CASES = [
    # (args, expected_prefix) — oczekiwane k = len(expected_prefix)
    (([1, 1, 1, 2, 2, 3],), [1, 1, 2, 2, 3]),
    (([0, 0, 1, 1, 1, 1, 2, 3, 3],), [0, 0, 1, 1, 2, 3, 3]),
    (([1],), [1]),
    (([2, 2, 2, 2],), [2, 2]),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        # Porównujemy zwrócone k oraz nums[:k] PO wywołaniu.
        nums = list(args[0])
        try:
            k = s.removeDuplicates(nums)
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if k == len(expected) and nums[:k] == expected:
            print(f"test_{i}: OK")
        else:
            got = nums[:k] if isinstance(k, int) else nums
            print(f"test_{i}: FAIL  got k={k!r} prefix={got!r}  expected k={len(expected)} prefix={expected!r}  args={args!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
