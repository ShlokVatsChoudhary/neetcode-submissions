class Solution:

    def encode(self, strs: List[str]) -> str:
        encode = ""
        for s in strs:
            encode += s
            encode += "`"
        return encode

    def decode(self, s: str) -> List[str]:
        decode = []
        l = 0
        r = 0
        while l < len(s):
            while s[r] != "`":
                r += 1
            decode.append(s[l:r])
            l = r+1
            r = l
        return decode