"""
LC 49 — Group Anagrams  [Medium]
https://leetcode.com/problems/group-anagrams/
"""
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped_words = {}
        result = []
        for word in strs:
            sorted_word = ''.join(sorted(word))
            grouped_words.setdefault(sorted_word, []).append(word)
        for values in grouped_words.values():
            result.append(values)
        return result
        


# Kolejność grup i kolejność słów w grupie nie mają znaczenia —
# porównujemy po posortowaniu słów w każdej grupie i posortowaniu listy grup.
CASES = [
    # (args, expected)
    ((["eat", "tea", "tan", "ate", "nat", "bat"],), [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]),
    (([""],), [[""]]),
    ((["a"],), [["a"]]),
    ((["abc", "abc", "abc"],), [["abc", "abc", "abc"]]),
]


def normalize(groups):
    return sorted(sorted(g) for g in groups)


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.groupAnagrams(list(args[0]))
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got is not None and normalize(got) == normalize(expected):
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
