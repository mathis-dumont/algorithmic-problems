class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        l = 0
        i = 0
        res = 0

        for char in s:
            while char in char_set:
                l-=1
                char_set.remove(s[i])
                i+=1
            char_set.add(char)
            l+=1
            res = max(l,res)
        return res
                

            