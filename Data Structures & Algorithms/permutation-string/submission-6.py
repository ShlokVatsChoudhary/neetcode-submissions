class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1 = len(s1)
        n2 = len(s2)
        if n1 > n2:
            return False  
        s1chars = Counter(s1)
        curr = Counter(s2[:n1])
        l = 0
        r = n1 - 1
        while r < n2:
            if curr == s1chars:
                return True
            r += 1
            if r < n2:
                curr[s2[r]] += 1
                curr[s2[l]] -= 1
                if curr[s2[l]] == 0:
                    del curr[s2[l]]
                l += 1
        return False