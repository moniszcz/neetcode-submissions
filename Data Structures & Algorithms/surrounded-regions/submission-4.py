class Solution:
    def solve(self, board: List[List[str]]) -> None:
        directions = [(0, 1), (-1, 0), (0, -1), (1, 0)]
        rows = len(board)
        cols = len(board[0])

        def in_bounds(r: int, c: int) -> bool:
            return 0 <= r < rows and 0 <= c < cols
    
        visited = set()

        def dfs(r: int, c: int) -> None:
            if not in_bounds(r, c):
                return 
            if board[r][c] != 'O':
                return 
            if (r, c) in visited:
                return

            visited.add((r, c))
            for dr, dc in directions:
                next_r = r + dr
                next_c = c + dc
                dfs(next_r, next_c)
            
            return

        for r in range(rows):
            for c in [0, cols - 1]:
                if board[r][c] == 'O' and (r, c) not in visited:
                    dfs(r, c)
        
        for r in [0, rows - 1]:
            for c in range(cols):
                if board[r][c] == 'O' and (r, c) not in visited:
                    dfs(r, c)

        for r in range(1, rows - 1):
            for c in range(1, cols - 1):
                if board[r][c] == 'O' and (r, c) not in visited:
                    board[r][c] = "X" 
        


