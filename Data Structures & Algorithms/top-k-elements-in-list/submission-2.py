class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        for x in nums:
            count[x] += 1
        maxk = 0
        ans = []
        while k > 0:
            maxv = 0 
            for key in count:
                if count[key] > maxv:
                    maxv = count[key]
                    maxk = key
            ans.append(maxk)
            count.pop(maxk)
            k -= 1
        return ans