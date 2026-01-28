class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        if not nums:
            return 0

        left = 0
        seen = set()
        curr_sum, max_sum = 0, 0

        for right in range(len(nums)):
            # invalid window
            while nums[right] in seen:
                seen.remove(nums[left])
                curr_sum -= nums[left]
                left += 1

            seen.add(nums[right])
            curr_sum += nums[right]
            curr_len = (right - left) + 1

            if curr_len == k:
                # valid window
                max_sum = max(max_sum, curr_sum)
                seen.remove(nums[left])
                curr_sum -= nums[left]
                left += 1

        return max_sum

        # Time Complexity: O(n)
        # Space Complexity: O(k)
