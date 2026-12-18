class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = 1
        right = 1
        n = len(nums)
        ans = n * [1]
        for x in range(n):
            ans[x] = left
            left *= nums[x]
        for x in range(n-1, -1, -1):
            ans[x] *= right
            right *= nums[x]
        return ans