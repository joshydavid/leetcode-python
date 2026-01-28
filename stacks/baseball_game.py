class Solution:
    def calPoints(self, operations):
        stack = []
        ADD, DOUBLE, INVALIDATE = "+", "D", "C"

        for ch in operations:
            if ch == INVALIDATE and stack:
                stack.pop()
            elif ch == DOUBLE and stack:
                stack.append(stack[-1] * 2)
            elif ch == ADD and len(stack) > 1:
                stack.append(stack[-2] + stack[-1])
            else:
                stack.append(int(ch))

        return sum(stack)

        # Time Complexity: O(n)
        # Space Complexity: O(n)
