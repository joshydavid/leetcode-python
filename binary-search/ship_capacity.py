class Solution:
    def shipWithinDays(self, weights, days):
        if not weights:
            return 0

        def can_ship(capacity):
            total = 0
            days_required = 1

            for weight in weights:
                total += weight
                if total > capacity:
                    days_required += 1
                    total = weight

            return days_required <= days

        l, r = max(weights), sum(weights)
        while l < r:
            mid = l + (r - l) // 2

            if can_ship(mid):
                r = mid
            else:
                l = mid + 1

        return l

        # Time Complexity: O(n log (sum(weights)))
        # Space Complexity: O(1)
