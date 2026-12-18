class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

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