class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = 0
        n = len(nums)
        maxReach = 0
        currEnd = 0
        for i in range(n-1):
            maxReach = max(maxReach, i + nums[i])
            if currEnd == i:
                jumps += 1
                currEnd = maxReach
            if currEnd >= n - 1:
                break
        return jumps