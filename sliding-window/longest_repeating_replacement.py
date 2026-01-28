class Solution:
    def characterReplacement(self, s, k):
        longest = 0
        l = 0
        s_count = [0] * 26

        for r in range(len(s)):
            s_count[ord(s[r]) - ord("A")] += 1

            # invalid window
            while (r - l + 1) - max(s_count) > k:
                s_count[ord(s[l]) - ord("A")] -= 1
                l += 1

            length = (r - l) + 1
            longest = max(longest, length)

        return longest

        # Time Complexity: O(n)
        # Space Complexity: O(1)
