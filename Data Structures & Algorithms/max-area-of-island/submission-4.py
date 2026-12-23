class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        area = 0
        visited = set()

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    area = max(area, 1)
                    cur_area, visited = self.bfs(grid, row, col, visited)
                    area = max(area, cur_area)
        return area
    
    def bfs(self, grid, row, col, visited) -> [int, set()]:
        q = collections.deque()
        q.append((row, col))
        current_area = 0

        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        while q:
            r, c = q.popleft()
            for dx, dy in directions:
                rx = r + dx
                cy = c + dy
                if (rx in range(len(grid)) and cy in range(len(grid[0])) and grid[rx][cy] == 1 and (rx,cy) not in visited):
                    visited.add((rx, cy))
                    current_area+=1
                    q.append((rx, cy))
        
        return [current_area, visited]