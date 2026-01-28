class Solution:
    def dailyTemperatures(self, temps):
        result = [0] * len(temps)
        stack = []

        for i, temp in enumerate(temps):
            while stack and temp > stack[-1][1]:
                idx, _ = stack.pop()
                result[idx] = i - idx

            stack.append((i, temp))

        return result

        # Time Complexity: O(n)
        # Space Complexity: O(n)
