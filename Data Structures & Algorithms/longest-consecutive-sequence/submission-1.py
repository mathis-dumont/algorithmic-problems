class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest = 0
        length = 0

        for num in nums:
            if num-1 not in nums_set:
                length +=1
                nxt = num+1
                while nxt in nums_set:
                    length+=1
                    nxt+=1
                longest = max(longest, length)
            length =0

        return longest

