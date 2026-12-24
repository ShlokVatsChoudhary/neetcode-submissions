class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1: 
            return 1
        if n == 2:
            return 2
        step2,step1 = 2,1
        stepn = 0
        for step in range(3,n+1):
            stepn = step1 + step2
            step1 = step2
            step2 = stepn
        return stepn