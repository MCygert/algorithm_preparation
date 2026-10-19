"""
LC 283 — Move Zeroes  [Easy]
https://leetcode.com/problems/move-zeroes/

Wg treści LC: modyfikuj nums w miejscu (in-place), bez kopii tablicy.
Funkcja nic nie zwraca; sprawdzana jest zawartość nums po wywołaniu.
"""
from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        write_position = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                write_number = nums[i]
                nums[i] = 0
                nums[write_position] = write_number
                write_position += 1



CASES = [
    # (args, expected_nums) — porównujemy nums PO wywołaniu
    (([1,2,3],), [1,2,3]),
    (([0, 1, 0, 3, 12],), [1, 3, 12, 0, 0]),
    (([0],), [0]),
    (([1],), [1]),
    (([0, 0, 0],), [0, 0, 0]),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        nums = list(args[0])
        try:
            s.moveZeroes(nums)
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if nums == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got nums={nums!r}  expected={expected!r}  args={args!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
