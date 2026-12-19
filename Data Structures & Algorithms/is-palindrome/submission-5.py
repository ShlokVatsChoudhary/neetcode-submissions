class Solution:
    def isPalindrome(self, s: str) -> bool:
        sc = ""
        for x in s:
            if x.isalnum():
                sc += x
        l = 0
        r = len(sc)-1
        sc = sc.lower()
        while l<=r:
            if sc[l] != sc[r]:
                return False
            l += 1
            r -= 1
        return True