from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        tcount = Counter(t)
        temp = Counter()
        have, need = 0, len(tcount)
        res = [-1, -1] 
        length = float("inf")
        l = 0
        for r in range(len(s)):
            c = s[r]
            temp[c] += 1
            if c in tcount and temp[c] == tcount[c]:
                have += 1
            while have == need:
                if (r - l + 1) < length:
                    length = r - l + 1
                    res = [l, r]
                left_char = s[l]
                temp[left_char] -= 1
                if left_char in tcount and temp[left_char] < tcount[left_char]:
                    have -= 1
                l += 1  
        best_l, best_r = res
        return s[best_l : best_r + 1] if length != float("inf") else ""
