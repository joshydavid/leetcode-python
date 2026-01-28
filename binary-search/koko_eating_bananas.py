import math

class Solution:
    def minEatingSpeed(self, piles, h):
        if not piles:
            return 0

        def k_works(num_banana):
            hour = 0
            for pile in piles:
                hour += math.ceil(pile / num_banana)

            return hour <= h

        l, r = 1, max(piles)

        while l < r:
            num_bananas = l + (r - l) // 2
            if k_works(num_bananas):
                # can we find a smaller amount?
                # num_bananas is a possible value
                r = num_bananas
            else:
                # num_bananas does not work, don't need to include
                l = num_bananas + 1

        return l

        # Time Complexity: O(n log(max(piles)))
        # Space Complexity: O(1)
