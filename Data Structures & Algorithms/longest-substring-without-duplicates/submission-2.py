class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars = set()
        length = 0
        l = 0
        for r, char in enumerate(s):
            while char in chars:
                chars.remove(s[l])
                l += 1
            else:
                length = max(length, r - l + 1)
            chars.add(char)
        return length