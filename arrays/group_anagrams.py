from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs):
        if not strs:
            return []

        mapping = defaultdict(list)
        for word in strs:
            key = self._get_key(word)
            mapping[key].append(word)

        return list(mapping.values())

    def _get_key(self, word):
        key = [0] * 26
        for ch in word:
            key[ord(ch) - ord("a")] += 1

        return str(key)

    # Time Complexity: O(n * k) where n is the number of strings in the array and k is the maximum length of a string
    # Space Complexity: O(n * k)
