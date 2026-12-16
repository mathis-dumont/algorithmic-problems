class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        rows, cols = len(grid), len(grid[0])

        visited = set()
        nb_islands = 0

        directions = [(-1,0),(1,0),(0,-1),(0,1)]

        def bfs(i,j):
            q = deque([(i,j)])
            visited.add((i,j))

            while q:
                for _ in range(len(q)):
                    r, c = q.popleft()
                    

                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc
                        if (0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '1' and (nr,nc) not in visited):
                            q.append((nr,nc))
                            visited.add((nr,nc))


        for i in range(rows):
            for j in range(cols):
                if (i,j) not in visited and grid[i][j]=='1':
                    bfs(i,j)
                    nb_islands += 1

        return nb_islands


