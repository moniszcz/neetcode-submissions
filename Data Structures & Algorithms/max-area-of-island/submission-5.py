class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        directions = [(-1, 0), (0, -1), (1, 0), (0, 1)]

        def in_bounds(r: int, c: int) -> bool:
            return 0 <= r < rows and 0 <= c < cols

        
        def bfs(r: int, c: int) -> int:
            queue = deque([(r, c)])
            grid[r][c] = -1

            area = 1
            while queue:
                r, c = queue.popleft()
                for dr, dc in directions:
                    next_r = r + dr
                    next_c = c + dc
                    if in_bounds(next_r, next_c) and grid[next_r][next_c] == 1:
                        queue.append((next_r, next_c))
                        grid[next_r][next_c] = -1
                        area += 1

            return area

        max_area = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    max_area = max(max_area, bfs(r, c))
        
        return max_area

        