class Solution:
    def mergeAlternately(self, word1, word2):
        if word1 and not word2:
            return word1

        if word2 and not word1:
            return word2

        i, j = 0, 0
        result = []

        while i < len(word1) and j < len(word2):
            result.append(word1[i])
            result.append(word2[j])
            i += 1
            j += 1

        result.extend(word1[i:])
        result.extend(word2[j:])

        return "".join(result)

    # Let A be the length of Word1
    # Let B be the length of Word2
    # Let T = A + B

    # Time: O(T)
    # Space: O(T)
