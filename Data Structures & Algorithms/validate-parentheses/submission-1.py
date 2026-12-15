class Solution:
    def isValid(self, s: str) -> bool:
        if not s:
            return True

        check = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }

        pile = []
        for char in s:
            if char in check:
                if not pile:
                    return False
                prev = pile.pop()
                if prev != check[char]:
                    return False
            else:
                pile.append(char)
        
        return True if not pile else False
                


            
