class Solution:
    def longestCommonPrefix(self, strs):
        longest_common = strs[0]
        k = len(longest_common)

        for str in strs[1:]:
            while str[:k] != longest_common:
                k -= 1
                if k == 0:
                    return ""

                longest_common = longest_common[:k]

        return longest_common

        # Time Complexity: O(n * m)
        # Space Complexity: O(1)
