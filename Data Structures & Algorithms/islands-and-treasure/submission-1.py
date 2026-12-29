class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS = len(grid)
        COLS = len(grid[0])
        directions = [(0, 1), (-1, 0), (0, -1), (1, 0)]

        def in_bounds(r: int, c: int) -> bool:
            return 0 <= r < ROWS and 0 <= c < COLS
     
        queue = deque()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    queue.append((r, c, 0))

        if not queue:
            return
        
        while queue:
            r, c, distance = queue.popleft()
            for dr, dc in directions:
                next_r, next_c = r + dr, c + dc
                if in_bounds(next_r, next_c) and grid[next_r][next_c] > distance + 1:
                    grid[next_r][next_c] = distance + 1
                    queue.append((next_r, next_c, distance + 1))
        
        return
        


