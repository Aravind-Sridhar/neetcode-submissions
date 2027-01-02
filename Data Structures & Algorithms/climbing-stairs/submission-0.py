class Solution:
    def climbStairs(self, n: int) -> int:
        return self._climbStairs(n,0, {})
    
    def _climbStairs(self,n,i, seen):

        if i in seen:
            return seen[i]

        if i>=n:
            return i==n
        
        total = 0
    
        total+=self._climbStairs(n, i+1, seen)
        total+=self._climbStairs(n, i+2, seen)

        seen[i] = total

        return seen[i]
        