class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)

        nums.sort()

        res = []

        for i in range(n):
            if nums[i] > 0:
                break
            r = n - 1
            l = i + 1
            

            if i > 0 and nums[i-1] == nums[i]:
                continue

            while l < r:
                total = nums[i] + nums[l] + nums[r]
                if total < 0:
                    l += 1
                elif total > 0:
                    r -= 1
                else:
                    res.append([nums[i],nums[l],nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l]==nums[l-1]:
                        l+=1
                    while l < r and nums[r]==nums[r+1]:
                        r-=1

        return res
                        
        


