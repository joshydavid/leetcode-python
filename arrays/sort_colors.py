class Solution:
    def sortColors(self, nums):
        """
        Dutch National Flag Algorithm

        [0 ... red-1] => all 0s
        [red ... white - 1] => all 1s
        [white ... blue] => unknown and has to be processed
        [blue + 1 ... end] => all 2s
        """

        r, w, b = 0, 0, len(nums) - 1

        while w <= b:
            if nums[w] == 0:
                (
                    nums[r],
                    nums[w],
                ) = (
                    nums[w],
                    nums[r],
                )
                r += 1
                w += 1
            elif nums[w] == 1:
                w += 1
            else:
                nums[w], nums[b] = nums[b], nums[w]
                b -= 1

        # Time Complexity: O(n)
        # Space Complexity: O(1)
