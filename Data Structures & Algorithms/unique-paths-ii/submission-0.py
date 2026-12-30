class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        return self.traverse(obstacleGrid, 0,0, {})

    def traverse(self,obstacleGrid,r,c,seen):
        pos = (r,c)
        if r >= len(obstacleGrid) or c >= len(obstacleGrid[0]):
            return 0
        
        if obstacleGrid[r][c] == 1:
            return 0

        if pos in seen:
            return seen[pos]

        if r == len(obstacleGrid)-1 and c == len(obstacleGrid[0])-1:
            return 1
        
        down = self.traverse(obstacleGrid, r+1,c,seen)
        right = self.traverse(obstacleGrid, r,c+1,seen)

        seen[pos] = down + right

        return seen[pos]