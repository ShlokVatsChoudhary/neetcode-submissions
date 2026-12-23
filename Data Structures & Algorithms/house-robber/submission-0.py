class Solution:
    def rob(self, nums: List[int]) -> int:
        last2, last1 = 0,0
        for money in nums:
            curr = max(money + last2, last1)
            last2 = last1
            last1 = curr
        return last1