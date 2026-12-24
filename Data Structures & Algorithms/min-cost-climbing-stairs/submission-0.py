class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        if n == 2:
            return min(cost)
        back1, back2 = cost[1], cost[0]
        for c in cost[2:]:
            curr = min(back1, back2)
            back2 = back1
            back1 = curr + c
        return min(back2, back1)