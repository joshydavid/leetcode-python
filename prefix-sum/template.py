class Solution:
    def template(self, nums, left, right):
        prefix_sum = [0] * len(nums)
        prefix_sum[0] = nums[0]

        for i in range(1, len(nums)):
            prefix_sum[i] = prefix_sum[i - 1] + nums[i]

        if left == 0:
            return prefix_sum[right]

        return prefix_sum[right] - prefix_sum[left - 1]


if __name__ == "__main__":
    solution = Solution()

    nums = [4, 2, 7, 8]
    result = solution.template(nums, 1, 3)
    print(result)
