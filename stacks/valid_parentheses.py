class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {")": "(", "}": "{", "]": "["}

        for ch in s:
            if ch not in mapping:
                # open bracket
                stack.append(ch)
            else:
                if stack and mapping[ch] == stack[-1]:
                    stack.pop()
                else:
                    return False

        return len(stack) == 0

        # Time Complexity: O(n)
        # Space Complexity: O(n)
