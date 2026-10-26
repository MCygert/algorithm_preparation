"""
LC 415 — Add Strings  [Easy]
https://leetcode.com/problems/add-strings/

num1 i num2 to nieujemne liczby całkowite zapisane jako napisy; zwróć ich sumę jako napis.
Wg treści LC: nie wolno zamieniać całych napisów na int (int(num1)) ani używać
bibliotek do dużych liczb.
Ograniczenia: 1 <= len(num1), len(num2) <= 10^4; same cyfry; brak zer wiodących
(poza samą liczbą "0").
"""


class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        num1_read = len(num1) - 1
        num2_read = len(num2) - 1
        cover = 0
        result = []
        while num1_read >= 0 or num2_read >= 0 or cover:
            number_1 = int(num1[num1_read]) if num1_read >= 0 else 0
            number_2 = int(num2[num2_read]) if num2_read >= 0 else 0
            total = number_1 + number_2 + cover
            result.append(str(total%10))
            cover = total // 10
            num1_read -= 1
            num2_read -= 1
        return "".join(result[::-1])


CASES = [
    # (args, expected)
    (("1", "9"), "10"),
    (("11", "123"), "134"),
    (("456", "77"), "533"),
    (("0", "0"), "0"),
    (("5", "3"), "8"),
    (("111", "111"), "222"),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.addStrings(*args)
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
