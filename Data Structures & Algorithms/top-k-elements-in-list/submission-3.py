class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if not nums:
            return []

        freq = {}

        for num in nums:
            freq[num] = freq.get(num,0) + 1
        
        list_freq = []
        for n, f in freq.items():
            list_freq.append((f,n))

        list_freq.sort(key = lambda x: x[0])

        res = []
        for i in range(k):
            res.append(list_freq[-i-1][1])
        return res






