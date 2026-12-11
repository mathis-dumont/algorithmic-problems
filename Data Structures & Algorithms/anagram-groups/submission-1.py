class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}

        for s in strs:
            anagram = ''.join(sorted(s))
            if anagram not in res:
                res[anagram] = [s]
            else:
                res[anagram].append(s)
        
        return list(res.values())

