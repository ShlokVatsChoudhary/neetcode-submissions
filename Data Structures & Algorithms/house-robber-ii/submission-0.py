class Solution:
    def dp(self, nums: list[int]) -> int:
        last1 = 0
        last2 = 0
        for money in nums:
            curr = max(money + last2, last1)
            last2 = last1
            last1 = curr
        return last1

    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        firstToLastSecond = self.dp(nums[0:n-1])
        secondToLast = self.dp(nums[1:])
        return max(firstToLastSecond, secondToLast)