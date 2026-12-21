class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if all(x < 0 for x in nums):
            return max(nums)

        maxsum = 0
        curr = 0
        for n in nums:
            curr += n
            if curr < 0:
                curr = 0
            maxsum = max(maxsum, curr)
        return maxsum