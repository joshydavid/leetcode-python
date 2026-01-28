class Solution:
    def addStrings(self, num1, num2):
        i, j = len(num1) - 1, len(num2) - 1
        carry = 0
        result = []

        while i >= 0 or j >= 0 or carry:
            i_val = int(num1[i]) if i >= 0 else 0
            j_val = int(num2[j]) if j >= 0 else 0
            curr_sum = i_val + j_val + carry

            last_digit = curr_sum % 10
            result.append(str(last_digit))

            carry = curr_sum // 10

            i -= 1
            j -= 1

        return "".join(reversed(result))

        # Time Complexity: O(n)
        # Sapce Complexity: O(n)
