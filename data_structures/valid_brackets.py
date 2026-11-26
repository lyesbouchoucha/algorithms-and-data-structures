"""
Valid brackets.

Given a string made of the characters ( ) [ ] { }, return True if every
opening bracket is closed by the matching bracket in the right order.

Thanks to Martin Greco for the discussion that led to this solution.
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_valid(s):
    """
    Check the brackets of s with a stack.

    The last bracket opened must be the first one closed (last in, first out),
    so each closing bracket must match the top of the stack.
    Time O(n), space O(n).
    """
    stack = []
    for c in s:
        if c in PAIRS:
            if not stack or stack[-1] != PAIRS[c]:
                # Nothing to close, or the wrong type of bracket.
                return False
            stack.pop()
        else:
            stack.append(c)
    # Brackets still on the stack were never closed.
    return len(stack) == 0

