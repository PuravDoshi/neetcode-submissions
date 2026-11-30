class Solution:
    def minWindow(self, s: str, t: str) -> str:
        s_map = {}
        t_map = {}
        if t == "":
            return ""
        n = len(t)
        m = len(s)
        for i in range(n):
            if t[i] not in t_map:
                t_map[t[i]] = 1
            else:
                t_map[t[i]] = t_map[t[i]] + 1
        have = 0
        need = len(t_map)
        left = 0
        res = [-1, -1]
        res_len = float("inf")

        for right in range(m):
            if s[right] not in s_map:
                s_map[s[right]] = 1
            else:
                s_map[s[right]] = s_map[s[right]] + 1
            if s[right] in t_map and s_map[s[right]] == t_map[s[right]]:
                have = have + 1
            while have == need:
                if (right - left + 1) < res_len:
                    res = [left, right]
                    res_len = right - left + 1

                s_map[s[left]] = s_map[s[left]] - 1
                if s[left] in t_map and s_map[s[left]] < t_map[s[left]]:
                    have = have - 1
                left = left + 1


        if res_len == float("inf"):
            return ""
        else:
            return s[res[0]: res[1]+1]
            