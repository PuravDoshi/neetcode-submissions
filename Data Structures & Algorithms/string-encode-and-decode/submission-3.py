class Solution:
    def encode(self, strs: List[str]) -> str:
        final = ""
        for s in strs:
            final = final + str(len(s)) + "#" + s
        return final

    def decode(self, s: str) -> List[str]:
        final = []
        i = 0
        n = len(s)
        while i < n:
            j = i
            length = ""
            while s[j] != "#":
                length = length + s[j]
                j = j + 1
            temp = s[j+1 : j+1+int(length)]
            final.append(temp)
            i = j + 1 + int(length)
        return final