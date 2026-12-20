class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        ans = []
        
        for i in range(n - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
                
            l = i + 1
            r = n - 1
            req = 0-nums[i]
            
            while l < r:
                curr_sum = nums[l] + nums[r]
                if curr_sum == req:
                    ans.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                elif curr_sum < req:
                    l += 1
                else:
                    r -= 1
                    
        return ans
