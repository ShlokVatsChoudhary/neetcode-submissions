class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        net = [a-b for a, b in zip(gas, cost)]
        if sum(net) < 0:
            return -1

        start = 0
        tank = 0
        for i, diff in enumerate(net):
            tank += diff
            if tank < 0:
                start = i + 1
                tank = 0
                
        return start