class Solution:
    def permute(self, nums):
        result, solution = [], []

        def backtrack():
            if len(solution) == len(nums):
                result.append(solution[:])
                return

            for num in nums:
                if num not in solution:
                    solution.append(num)
                    backtrack()
                    solution.pop()

        backtrack()
        return result
