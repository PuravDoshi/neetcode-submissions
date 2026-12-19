class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            temp = [0] * 26
            for i in s:
                temp[ord(i) - 97] = temp[ord(i) - 97] + 1
            res[tuple(temp)].append(s)
        return list(res.values())