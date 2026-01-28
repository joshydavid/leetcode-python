class Solution:
    def minDays(self, bloomDay, m, k):
        total_flowers = len(bloomDay)
        if not total_flowers or total_flowers < m * k:
            return -1

        def _can_make(day):
            num_bouquets = 0
            num_flowers = 0

            for bloom_day in bloomDay:
                if bloom_day > day:
                    num_flowers = 0
                    continue

                num_flowers += 1
                if num_flowers == k:
                    num_bouquets += 1
                    num_flowers = 0

            return num_bouquets >= m

        l, r = min(bloomDay), max(bloomDay)
        while l < r:
            mid = l + (r - l) // 2
            if _can_make(mid):
                r = mid
            else:
                l = mid + 1

        return l

    # Time Complexity: O(n log(max(bloomDay)))
    # Space Complexity: O(1)
