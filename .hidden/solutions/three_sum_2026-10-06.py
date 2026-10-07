"""
LC 15 — 3Sum  [Medium]
https://leetcode.com/problems/3sum/
"""
from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            left = i + 1
            right = len(nums) - 1
            while left < right:
                tmp_sum = nums[i] + nums[left] + nums[right]
                if tmp_sum == 0:
                    result.append([nums[i], nums[left], nums[right]])
                    new_left_index = left
                    new_right_index = right 
                    while nums[left] == nums[new_left_index] and new_left_index < right:
                        new_left_index += 1
                    left = new_left_index
                    while nums[right] == nums[new_right_index] and new_right_index > left:
                        new_right_index -=1
                    right = new_right_index 
                elif tmp_sum < 0:
                    left += 1
                else:
                    right -= 1
        return result

 # [2, 1, 0, -1, -1, -4]           

 # i = 2

# tmp = -3

CASES = [
    # (args, expected)
    (([-1, 0, 1, 2, -1, -4],), [[-1, -1, 2], [-1, 0, 1]]),
    (([0, 1, 1],), []),
    (([0, 0, 0],), [[0, 0, 0]]),
    (([1, 2, 3],), []),
    (([5, 5, 5, 5],), []),
]


def normalize(triplets):
    # Kolejność trójek i kolejność liczb w trójce nie ma znaczenia (wg treści LC).
    # Porównujemy posortowaną listę posortowanych trójek — duplikaty trójek
    # NIE są usuwane, więc zwrócenie tej samej trójki dwa razy = FAIL.
    return sorted(sorted(t) for t in triplets)


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.threeSum(*args)
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        try:
            ok = normalize(got) == normalize(expected)
        except TypeError:
            ok = False
        if ok:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
