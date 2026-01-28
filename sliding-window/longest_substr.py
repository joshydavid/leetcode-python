class Solution:
    def lengthOfLongestSubstring(self, s):
        if not s:
            return 0

        char_set = set()
        longest = 0
        l = 0

        for r in range(len(s)):
            # invalid window
            while s[r] in char_set:
                char_set.remove(s[l])  # removes the left most (duplicate)
                l += 1

            char_set.add(s[r])
            curr_len = r - l + 1
            longest = max(longest, curr_len)

        return longest

        # Time Complexity: O(n)
        # Space Complexity: O(n)
