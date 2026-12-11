class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        freq_s = {}
        freq_t = {}

        for elt_s in s :
            freq_s[elt_s] = freq_s.get(elt_s,0) + 1

        for elt_t in t :
            freq_t[elt_t] = freq_t.get(elt_t,0) + 1
        
        return freq_s == freq_t
        

