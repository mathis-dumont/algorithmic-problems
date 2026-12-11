class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        if n <= 1:
            return 

        sol = {}

        for j,v in enumerate(nums):
            sol[target-v] = j
        
        for i,v in enumerate(nums):
            if v in sol and i != sol[v]:
                return [i,sol[v]]

        



