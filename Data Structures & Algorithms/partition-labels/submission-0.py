class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        final = []
        curr = ""
        ss = s
        for x in ss:
            curr += x
            s = s[1:]
            if all(ch not in s for ch in set(curr)):
                final.append(len(curr))
                curr = ""

        return final