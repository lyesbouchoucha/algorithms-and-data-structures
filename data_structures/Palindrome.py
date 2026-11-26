"""
Palindrome anagram.

Given a string, decide whether its letters can be rearranged into a
palindrome, and if so return one such palindrome.

Thanks to Martin Greco for for suggesting this problem!.
"""


def palindrome_anagram(s):
    """
    Return a palindrome made of the letters of s, or None if none exists.

    A palindrome reads the same in both directions, so every character must
    appear an even number of times, except at most one which sits in the middle.
    Time O(n), space O(k) where k is the number of distinct characters.
    """
    counts = {}
    for c in s:
        counts[c] = counts.get(c, 0) + 1

    half = []
    middle = ""
    for c, count in counts.items():
        if count % 2 == 1:
            if middle:
                # A second character with an odd count: no palindrome exists.
                return None
            middle = c
        # Each pair of c gives one copy on the left half.
        half.append(c * (count // 2))

    left = "".join(half)
    return left + middle + left[::-1]


