class Solution:
    def canJump(self, nums: List[int]) -> bool:
        req = 1
        n = len(nums)
        for i in range(n-2,-1,-1):
            if nums[i] >= req:
                req = 1
            else:
                req += 1
        return req == 1