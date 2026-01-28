class Solution:
    def nextGreaterElement(self, nums):
        result = [-1] * len(nums)
        stack = []

        for i, num in enumerate(nums):
            while stack and num > nums[stack[-1]]:
                idx = stack.pop()
                result[idx] = num

            stack.append(i)

        return result

        # Time Complexity: O(n)
        # Space Complexity: O(n)


if __name__ == "__main__":
    solution = Solution()

    nums = [2, 1, 3, 2, 4, 3]
    result = solution.nextGreaterElement(nums)
    assert result == [3, 3, 4, 4, -1, -1]
    print(result)
    print("Test Case Passed!")
