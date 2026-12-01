class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        res = [0] * n
        stack = []
        for i, t in enumerate(temperatures):
            while len(stack) > 0 and t > stack[-1][0]:
                temp = stack.pop()
                days = i - temp[1]
                res[temp[1]] = days
            stack.append([t, i])
        return res