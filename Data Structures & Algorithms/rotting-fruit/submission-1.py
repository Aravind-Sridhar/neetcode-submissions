from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque([])
        visited = set()
        res = [0]

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 2:
                    queue.append((r,c,0))

        for val in queue:
            r,c, dist = val
            visited.add((r,c))
        
        while queue:
            r, c , dist = queue.popleft()

            directions = [
                (1,0),
                (-1,0),
                (0,1),
                (0,-1)
            ]

            for dr, dc in directions:
                nr = r+dr
                nc = c+dc

                if nr < 0 or nc < 0 or nr >= len(grid) or nc >= len(grid[0]) or grid[nr][nc] != 1:
                    continue
                
                if (nr,nc) not in visited:
                    visited.add((nr,nc))
                    grid[nr][nc] = 2
                    queue.append((nr,nc,dist+1))
                    res.append(dist+1)
        
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    return -1

        return max(res)    
