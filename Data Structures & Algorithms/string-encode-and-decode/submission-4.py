class Solution:

    def encode(self, strs: List[str]) -> str:
        encode = ""
        for s in strs:
            encode += str(len(s)) + '#'
            encode += s
        return encode

    def decode(self, s: str) -> List[str]:
        decode = []
        l = 0
        r = 0
        while l < len(s):
            while s[r] != '#':
                r += 1
            length = int(s[l:r])
            decode.append(s[r+1:r+1+length])
            l = r + 1 + length
            r  = l
        return decode