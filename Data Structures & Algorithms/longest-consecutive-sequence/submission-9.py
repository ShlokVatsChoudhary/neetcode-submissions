class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
            
        numS = sorted(nums)
        max_streak = 1
        current_streak = 1
        
        for i in range(1, len(numS)):
            if numS[i] == numS[i - 1]:
                continue
            elif numS[i] == numS[i - 1] + 1:
                current_streak += 1
            else:
                max_streak = max(max_streak, current_streak)
                current_streak = 1
        return max(max_streak, current_streak)