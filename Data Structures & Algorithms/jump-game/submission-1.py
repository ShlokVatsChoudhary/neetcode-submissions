class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        minJump = 1
        for i in range(n - 2, -1, -1):
            if nums[i] >= minJump:
                minJump = 1
            else:
                minJump += 1
        return minJump == 1