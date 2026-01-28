class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_len, t_len = len(s), len(t)
        if s_len != t_len:
            return False

        count_s, count_t = [0] * 26, [0] * 26

        for i in range(s_len):
            count_s[ord(s[i]) - ord("a")] += 1
            count_t[ord(t[i]) - ord("a")] += 1

        return count_s == count_t

        # Time Complexity: O(n)
        # Space Complexity: O(1)
