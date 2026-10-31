"""
Sesja idiomów Pythona (jednorazowa, ~60 min)

Każde ćwiczenie ma w docstringu:
- co ma zwrócić funkcja,
- jakiego narzędzia użyć (to jest cel ćwiczenia — rozwiązanie inną drogą się nie liczy),
- krótki przykład użycia narzędzia na innych danych.

Ciała funkcji wypełnij sam. Odpal: python code/python_idioms.py
Wszystkie ćwiczenia zrobisz w 1–5 linijkach.
"""
import heapq
from collections import Counter, defaultdict, deque


# ---------------------------------------------------------------- 1. dict.get
def count_chars(text):
    """
    Zwróć słownik {znak: ile razy występuje}.
    Narzędzie: d[key] = d.get(key, 0) + 1   (bez if/else)

        prices = {"apple": 3}
        prices.get("apple", 0)   # 3
        prices.get("pear", 0)    # 0 — brak klucza, brak KeyError
    """
    counter = {}
    for char in text:
        counter[char] = counter.get(char, 0)  + 1
    return counter




# ---------------------------------------------------------- 2. dict.setdefault
def group_by_length(words):
    """
    Zwróć słownik {długość: [słowa tej długości w kolejności wystąpienia]}.
    Narzędzie: d.setdefault(key, []).append(x)

        d = {}
        d.setdefault("a", []).append(1)   # d == {"a": [1]}
        d.setdefault("a", []).append(2)   # d == {"a": [1, 2]} — lista już była
    """
    lenght_of_words = {}
    for word in words:
        lenght_of_words.setdefault(len(word), []).append(word)
    return lenght_of_words


# ---------------------------------------------- 3. defaultdict + enumerate
def positions(nums):
    """
    Zwróć słownik {wartość: [indeksy, pod którymi występuje]} jako zwykły dict.
    Narzędzia: defaultdict(list), enumerate(nums), na końcu dict(...)

        d = defaultdict(int)
        d["x"] += 1              # brak KeyError — domyślnie int() == 0
        for i, ch in enumerate("ab"):
            ...                  # (0, "a"), (1, "b")
    """
    d = defaultdict(list)
    for i, num in enumerate(nums):
        d[num].append(i)
    return dict(d)


# ------------------------------------------------------ 4. Counter.most_common
def top_letters(text, n):
    """
    Zwróć n najczęstszych znaków jako listę krotek (znak, liczba),
    od najczęstszego. Remisy: w kolejności pierwszego wystąpienia.
    Narzędzie: Counter(...).most_common(n)

        Counter([3, 1, 3, 2, 3, 1])                  # Counter({3: 3, 1: 2, 2: 1})
        Counter([3, 1, 3, 2, 3, 1]).most_common(1)   # [(3, 3)]
    """
    counter = Counter(text) 
    return counter.most_common(n)

# --------------------------------------------------- 5. Counter — odejmowanie
def missing_letters(have, need):
    """
    Masz litery `have`, potrzebujesz liter `need`. Zwróć słownik
    {litera: ile jeszcze brakuje}, tylko dla liter, których brakuje.
    Narzędzie: Counter - Counter  (zostają tylko dodatnie liczniki), dict(...)

        Counter("aab") - Counter("ab")    # Counter({"a": 1})
        Counter("ab") - Counter("aab")    # Counter() — ujemne znikają
    """
    have_counter = Counter(have)
    need_counter = Counter(need)
    return dict(need_counter - have_counter)


# ------------------------------------------------------- 6. deque(maxlen=...)
def last_k(stream, k):
    """
    Zwróć listę ostatnich k elementów `stream` (albo wszystkich, jeśli jest ich mniej).
    Narzędzie: deque(..., maxlen=k) — przy przepełnieniu sam wyrzuca najstarszy

        q = deque(maxlen=2)
        q.append(1); q.append(2); q.append(3)   # deque([2, 3])
    """
    q = deque(maxlen=k)
    for item in stream:
        q.append(item)
    return list(q)


# ---------------------------------------------- 7. deque — kolejka FIFO
def process_queue(tasks):
    """
    `tasks` to lista par (nazwa, ile_rund). W każdym kroku bierzesz zadanie
    z początku kolejki; jeśli ile_rund > 1, wraca na koniec z ile_rund - 1,
    jeśli == 1 — jest skończone. Zwróć listę nazw w kolejności kończenia.
    Narzędzia: deque(tasks), popleft(), append()

        q = deque([1, 2])
        q.popleft()   # 1, O(1) — list.pop(0) to O(n)
        q.append(3)   # deque([2, 3])
    """
    q = deque(tasks)
    results = []
    while len(q) > 0:
        temp = q.popleft()
        if temp[1] > 1:
            q.append((temp[0], temp[1]-1))
        else:
            results.append(temp[0])
    return results

# --------------------------------------------- 8. heapq — kopiec minimum
def pop_in_order(nums):
    """
    Zwróć elementy `nums` od najmniejszego, zdejmując je z kopca jeden po drugim.
    Nie używaj sort/sorted. Nie modyfikuj wejścia (zrób kopię).
    Narzędzia: heapq.heapify(lista), heapq.heappop(lista)

        h = [5, 1, 4]
        heapq.heapify(h)     # in place, O(n); h[0] == 1 (najmniejszy zawsze na h[0])
        heapq.heappop(h)     # 1, O(log n)
        heapq.heappush(h, 0) # O(log n)
    """
    nums_copy = list(nums)
    heapq.heapify(nums_copy)
    results = []
    while len(nums_copy) > 0:
        results.append(heapq.heappop(nums_copy))
    return results


# --------------------------------------- 9. heapq — kopiec maksimum przez minus
def k_largest(nums, k):
    """
    Zwróć k największych elementów, od największego.
    Narzędzie: heapq ma tylko kopiec MINIMUM — wrzuć -x, zdejmij i odwróć znak.
    Nie używaj heapq.nlargest ani sort/sorted.

        h = []
        heapq.heappush(h, -7)
        -heapq.heappop(h)    # 7
    """
    h = []
    for num in nums:
        heapq.heappush(h, -num)
    results = []
    for _ in range(k):
        results.append(-heapq.heappop(h))
    return results


# ------------------------------------------------------ 10. sorted(key=...)
def sort_people(people):
    """
    `people` to lista krotek (imię, wiek). Posortuj: wiek MALEJĄCO,
    przy remisie imię ROSNĄCO (alfabetycznie). Zwróć nową listę.
    Narzędzie: sorted(..., key=lambda p: (...)) — klucz jako krotka,
    minus przed liczbą odwraca kolejność.

        sorted(["bb", "a", "ccc"], key=len)              # ["a", "bb", "ccc"]
        sorted([(1, "b"), (1, "a")], key=lambda t: (t[0], t[1]))
    """
    return sorted(people, key=lambda t: (-t[1], t[0]))


# ---------------------------------------------------------------- 11. zip
def neighbour_diffs(nums):
    """
    Zwróć listę różnic sąsiadów: [nums[1] - nums[0], nums[2] - nums[1], ...].
    Narzędzie: zip(nums, nums[1:]) — bez range(len(...)) i bez indeksów.

        list(zip([1, 2, 3], "abc"))   # [(1, "a"), (2, "b"), (3, "c")]
        list(zip([1, 2], [9]))        # [(1, 9)] — kończy na krótszym
    """
    neighbour_pairs = zip(nums, nums[1:])
    results = []
    for neighbour_1, neighbour_2 in neighbour_pairs:
        results.append(neighbour_2 - neighbour_1)
    return results



def transpose(matrix):
    """
    Zwróć transpozycję macierzy jako listę list (wiersze ↔ kolumny).
    Narzędzie: zip(*matrix) — gwiazdka rozpakowuje wiersze jako osobne argumenty.

        list(zip(*[[1, 2], [3, 4]]))   # [(1, 3), (2, 4)] — krotki, nie listy
    """
    return [list(row) for row in zip(*matrix)]


# ------------------------------------------- 12. generatory w sum() / max()
def count_long_words(words, min_len):
    """
    Zwróć, ile słów ma długość >= min_len. Jedna linijka.
    Narzędzie: sum(... for ...) z warunkiem jako bool (True == 1)

        sum(x > 2 for x in [1, 3, 5])   # 2
    """
    return sum(len(x) >= min_len for x in words)


def longest_word_length(words):
    """
    Zwróć długość najdłuższego słowa; dla pustej listy 0. Jedna linijka.
    Narzędzie: max(... for ..., default=0)

        max((x * 2 for x in []), default=-1)   # -1, bez ValueError
    """
    return max((len(x) for x in words), default=0)


CASES = [
    # (funkcja, args, expected)
    (count_chars, ("abca",), {"a": 2, "b": 1, "c": 1}),
    (count_chars, ("",), {}),
    (group_by_length, (["hi", "cat", "yo", "dog", "a"],), {2: ["hi", "yo"], 3: ["cat", "dog"], 1: ["a"]}),
    (group_by_length, ([],), {}),
    (positions, ([5, 3, 5, 5, 3],), {5: [0, 2, 3], 3: [1, 4]}),
    (positions, ([],), {}),
    (top_letters, ("banana", 2), [("a", 3), ("n", 2)]),
    (top_letters, ("abc", 2), [("a", 1), ("b", 1)]),
    (missing_letters, ("aabc", "aaabd"), {"a": 1, "d": 1}),
    (missing_letters, ("abc", "cab"), {}),
    (last_k, ([1, 2, 3, 4, 5], 3), [3, 4, 5]),
    (last_k, ([1, 2], 5), [1, 2]),
    (process_queue, ([("A", 2), ("B", 1), ("C", 3)],), ["B", "A", "C"]),
    (process_queue, ([],), []),
    (pop_in_order, ([5, 1, 4, 1, 3],), [1, 1, 3, 4, 5]),
    (pop_in_order, ([],), []),
    (k_largest, ([5, 1, 9, 3, 7], 3), [9, 7, 5]),
    (k_largest, ([2, 2, 2], 2), [2, 2]),
    (sort_people, ([("Ola", 30), ("Adam", 25), ("Ewa", 30), ("Bob", 25)],),
     [("Ewa", 30), ("Ola", 30), ("Adam", 25), ("Bob", 25)]),
    (neighbour_diffs, ([1, 4, 9, 16],), [3, 5, 7]),
    (neighbour_diffs, ([7],), []),
    (transpose, ([[1, 2, 3], [4, 5, 6]],), [[1, 4], [2, 5], [3, 6]]),
    (count_long_words, (["a", "abc", "abcd", "ab"], 3), 2),
    (longest_word_length, (["a", "abc", "ab"],), 3),
    (longest_word_length, ([],), 0),
]


def run():
    failed = 0
    for i, (func, args, expected) in enumerate(CASES, 1):
        label = f"test_{i} ({func.__name__})"
        try:
            got = func(*args)
        except Exception as e:
            print(f"{label}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got == expected:
            print(f"{label}: OK")
        else:
            print(f"{label}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()
