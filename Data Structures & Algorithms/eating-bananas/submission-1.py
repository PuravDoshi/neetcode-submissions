class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        mid = 0
        min_eating_speed = float("inf")
        while l <= r:
            time = 0
            mid = (l + r) // 2
            for p in piles:
                time = time + math.ceil(p / mid)
            if time > h:
                l = mid + 1
            else:
                min_eating_speed = min(min_eating_speed, mid)
                r = mid - 1
        return min_eating_speed