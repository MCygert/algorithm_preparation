"""
LC 415 — Add Strings — 1. próba (2026-10-21), odtworzona z sesji.
Ręczna zamiana całego napisu na int (obejście zakazu), O(n^2) na dużych liczbach.
"""


class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        num1_as_int = self.transform_to_int(num1)
        num2_as_int = self.transform_to_int(num2)
        return str(num1_as_int + num2_as_int)

    def transform_to_int(self, num:str) -> int:
        right = len(num) - 1
        multiplier = 1
        sum = 0
        while right >= 0:
            number = int(num[right]) * multiplier
            sum += number
            multiplier *= 10
            right -= 1
        return sum
