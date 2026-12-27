class TimeMap:
    def __init__(self):
        self.hash_map = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.hash_map:
            self.hash_map[key] = []
        self.hash_map[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        result = self.hash_map.get(key,[])
        final = ""
        n = len(result)
        low = 0
        high = n - 1
        while low <= high:
            mid = (low + high) // 2
            if result[mid][1] <= timestamp:
                final = result[mid][0]
                low = mid + 1
            else:
                high = mid - 1
        return final
        