from collections import defaultdict
from typing import List

class Solution:
    def listWords(self, s: str) -> tuple:
        word = [0] * 26
        for x in s:
            word[ord(x) - ord('a')] += 1
        return tuple(word)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramMap = defaultdict(list)
        for s in strs:
            anagramMap[self.listWords(s)].append(s)
        return list(anagramMap.values())
