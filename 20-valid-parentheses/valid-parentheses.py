class Solution:
    def isValid(self, s: str) -> bool:

        
        pair = {
            ")": "(",
            "}": "{",
            "]": "["
        }
        a=[]
        for i in s:
            if i not in pair:
                a.append(i)
            else:
                if not a:
                    return False
            
                if a[-1] == pair[i]:
                    a.pop()
                else:
                    return False

        return len(a) == 0 

        