class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
        - s1 fixed
        - s2 dynamic (scanning)
        - let x be the length of s1
        - let y be the length of s2
        """

        x, y = len(s1), len(s2)
        if x > y:
            return False

        x_count, y_count = [0] * 26, [0] * 26
        for i in range(x):
            x_count[ord(s1[i]) - ord("a")] += 1
            y_count[ord(s2[i]) - ord("a")] += 1

        if x_count == y_count:
            return True

        # fixed variation sliding window
        for i in range(x, y):
            left = i - x

            # shrink left
            y_count[ord(s2[left]) - ord("a")] -= 1

            # expand right
            y_count[ord(s2[i]) - ord("a")] += 1

            if x_count == y_count:
                return True

        return False

        # Time Complexity: O(x + y)
        # Space Complexity: O(1)
