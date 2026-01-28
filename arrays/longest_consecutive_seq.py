class Solution:
    def longestConsecutive(self, nums):
        if not nums:
            return 0

        longest = 0
        num_set = set(nums)

        for num in num_set:
            if (num - 1) not in num_set:
                # start of a sequence
                curr_len = 1

                while (num + 1) in num_set:
                    curr_len += 1
                    num += 1

                longest = max(longest, curr_len)

        return longest

        # Time Complexity: O(n)
        # Space Complexity: O(n)


if __name__ == "__main__":
    solution = Solution()

    nums = [2, 20, 4, 10, 3, 4, 5]
    result = solution.longestConseuctive(nums)
    assert result == 4
    print("Test Case Passed!")
    print(result)
