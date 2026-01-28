class Solution:
    def combinationSum2(self, candidates, target):
        candidates.sort()
        result, solution = [], []

        def backtrack(i, curr_sum):
            if curr_sum == target:
                result.append(solution[:])
                return

            if i == len(candidates) or curr_sum > target:
                return

            for idx in range(i, len(candidates)):
                if idx > i and candidates[idx] == candidates[idx - 1]:
                    continue

                solution.append(candidates[idx])
                backtrack(idx + 1, candidates[idx] + curr_sum)
                solution.pop()

        backtrack(0, 0)
        return result
