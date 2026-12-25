from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l1,l2 = len(s1), len(s2)
        arr = s2[:l1]

        if Counter(arr) == Counter(s1):
            return True

        for end in range(l2-l1):
            arr = arr[True:]
            arr+=s2[l1+end]
        
            if Counter(arr) == Counter(s1):
                return True
        
        return False