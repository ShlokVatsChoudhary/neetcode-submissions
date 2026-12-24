class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1: 
            return 1
        if n == 2:
            return 2 
        # tabulation dp
        steps = n * [0]
        steps[0] = 1
        steps[1] = 2
        for x in range(2, n):
            steps[x] = steps[x-1] + steps[x-2]
        return steps[-1]