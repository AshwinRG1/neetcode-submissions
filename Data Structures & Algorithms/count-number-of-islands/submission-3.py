class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row = len(grid)
        col = len(grid[0])
        res = 0

        def bfs(r: int, c: int):
            q = deque()
            q.append((r,c))

            while q:
                x,y = q.popleft()
                dirs = [[0,1],[1,0],[0,-1],[-1,0]]
                for dx,dy in dirs:
                    nx = x + dx
                    ny = y + dy
                    if (0 <= nx < row and 0 <= ny < col and grid[nx][ny] == "1"):
                        q.append((nx,ny))
                        grid[nx][ny] = 0
        for r in range(row):
            for c in range(col):
                if (grid[r][c] == "1"):
                    res += 1
                    bfs(r,c)



        return res
