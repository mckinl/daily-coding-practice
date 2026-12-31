"""Day 31: edit distance (Levenshtein) with dynamic programming."""


def edit_distance(a, b):
    """Return the fewest single-character edits turning a into b.

    An edit is an insertion, a deletion, or a substitution. Keep only
    two DP rows: prev[j] is the distance between the part of a seen so
    far and b[:j]. For each next character of a, the new row takes the
    cheapest of delete (prev[j] + 1), insert (cur[j - 1] + 1), and
    substitute-or-match (prev[j - 1] + cost). Runs in O(len(a) * len(b))
    time and O(len(b)) space.
    """
    prev = list(range(len(b) + 1))
    for i, char_a in enumerate(a, start=1):
        cur = [i]
        for j, char_b in enumerate(b, start=1):
            cost = 0 if char_a == char_b else 1
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + cost))
        prev = cur
    return prev[len(b)]


if __name__ == "__main__":
    assert edit_distance("", "") == 0
    assert edit_distance("abc", "abc") == 0
    assert edit_distance("", "abc") == 3
    assert edit_distance("abc", "") == 3
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("flaw", "lawn") == 2
    assert edit_distance("intention", "execution") == 5
    print("All tests passed.")
