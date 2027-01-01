class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1chars = Counter(s1)
        n = len(s2)
        l=0
        r=l+len(s1)-1
        while r<n:
            curr = Counter(s2[l:r+1])
            if curr == s1chars:
                return True
            else:
                l += 1
                r += 1
        return False
