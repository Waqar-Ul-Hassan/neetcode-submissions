class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        islands, visited = 0, set()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r, c) not in visited:
                    visited = self.bfs(grid, r, c, visited)
                    islands += 1
        return islands

    def bfs(self, grid, row, col, visited):
        q = collections.deque()
        rows, cols = len(grid), len(grid[0])
        q.append((row, col))
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        while q:
            r, c = q.popleft()
            for dx, dy in directions:
                rx, cy = r+dx, c+dy
                if (rx < rows and cy < cols and rx >= 0 and cy >= 0 and grid[rx][cy] == "1" and (rx, cy) not in visited):
                    visited.add((rx, cy))
                    q.append((rx,cy))
        return visited