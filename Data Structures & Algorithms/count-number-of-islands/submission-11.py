class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        directions = [(-1, 0), (0, -1), (1, 0), (0, 1)]

        def in_bound(r: int, c: int) -> bool:
            return 0 <= r < rows and 0 <= c < cols

        def dfs(r: int, c: int) -> None:
            if not in_bound(r, c): 
                return   
            if grid[r][c] != "1":
                return
            grid[r][c] = "-1"
            for dr, dc in directions:
                next_r, next_c = r + dr, c + dc
                dfs(next_r, next_c)
            return 

        number_of_islands = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    dfs(r, c)
                    number_of_islands += 1
        
        return number_of_islands
        