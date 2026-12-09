class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count={}
        for char in s:
            if char not in count:
                count[char] = 1
            else:
                count[char] += 1
        
        for char in t:
            if char in count and count[char] > 0:
                count[char] -= 1
            else:
                return False
        
        for s in count:
           if count[s] > 0:
            return False
        
        return True

        