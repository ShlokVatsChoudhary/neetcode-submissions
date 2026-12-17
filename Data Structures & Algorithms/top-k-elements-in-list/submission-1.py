class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums).most_common(k)
        ans = []
        for x in range(k):
            ans.append(count[x][0])
        return ans
            