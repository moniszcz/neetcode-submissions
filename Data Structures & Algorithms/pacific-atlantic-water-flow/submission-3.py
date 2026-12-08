class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights)
        cols = len(heights[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        node_to_flow = {}
        visited = set()

        def can_flow(i: int, j: int) -> Tuple[bool, bool]:
            if (i, j) in node_to_flow:
                return node_to_flow[(i, j)]
            if (i, j) in visited:
                return False, False
            
            visited.add((i, j))

            can_reach_pacific = False
            can_reach_atlantic = False

            for di, dj in directions:
                next_i = i + di
                next_j = j + dj

                # Pacific is at row: -1 and column: -1
                if next_i == -1 or next_j == -1:
                    can_reach_pacific = True
                    continue
                # Atlantic is at row: rows and column: cols
                elif next_i == rows or next_j == cols:
                    can_reach_atlantic = True
                    continue
                # above conditions checks wheter we are out of bounds
                # now we need to check if cell [next_i][next_j] has lower or equal value
                if heights[next_i][next_j] <= heights[i][j]: 
                    next_node_can_reach_pacific, next_node_can_reach_atlantic = can_flow(next_i, next_j)
                    if next_node_can_reach_pacific:
                        can_reach_pacific = True
                    if next_node_can_reach_atlantic:
                        can_reach_atlantic = True
            
            return can_reach_pacific, can_reach_atlantic

        output = []
        for r in range(rows):
            for c in range(cols):
                visited = set()
                can_reach_pacific, can_reach_atlantic = can_flow(r, c)
                node_to_flow[(r, c)] = (can_reach_pacific, can_reach_atlantic)
                if can_reach_pacific and can_reach_atlantic:
                    output.append([r, c])

        return output

        