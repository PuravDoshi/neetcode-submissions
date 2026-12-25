class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_eating_speed = float("inf")
        low = 1
        high = max(piles)
        while low <= high:
            mid = (low + high) // 2
            time = 0
            for p in piles:
                time = time + math.ceil(p/mid)
            if time > h:
                low = mid + 1
            else:
                min_eating_speed = min(min_eating_speed, mid)
                high = mid - 1
        return min_eating_speed