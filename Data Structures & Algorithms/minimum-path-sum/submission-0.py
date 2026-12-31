class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        return self.traverse(grid, 0, 0, {})

    def traverse(self, grid, r, c, seen):
        pos = (r,c)
        if pos in seen:
            return seen[pos]
        
        down,right = 0,0
        if r >=len(grid) or c>=len(grid[0]):
            return float('inf')
        
        if r ==len(grid)-1 and c==len(grid[0])-1:
            return grid[r][c]

        down += self.traverse(grid, r+1, c, seen)
        right += self.traverse(grid,r,c+1,seen)

        seen[pos]  = grid[r][c]+min(down, right)

        return seen[pos]