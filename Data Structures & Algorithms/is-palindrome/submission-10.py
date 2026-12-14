class Solution:
    def isPalindrome(self, s: str) -> bool:
        if not s:
            return True

        def is_alpha_num(letter):
            if (ord(letter) >= ord('a') and ord(letter) <= ord('z')) or (ord(letter)>= ord('A') and ord(letter) <= ord('Z')) or (ord(letter) >= ord('0') and ord(letter) <= ord('9')):
                return True
            else:
                return False

        i,j = 0, len(s)-1

        while i < j:
            print((i,j))
            if not is_alpha_num(s[i]):
                i+=1
            elif not is_alpha_num(s[j]):
                j-=1
            elif s[i].lower()!=s[j].lower():
                return False
            else:
                i+=1
                j-=1
        return True
        
            


        