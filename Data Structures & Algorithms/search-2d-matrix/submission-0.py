class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)

        for row in range(rows):
            l, r = 0, len(matrix[0]) - 1
            if target > matrix[row][r]:
                continue
            if  matrix[row][l] == target or matrix[row][r] == target:
                return True

            if matrix[row][l] < target < matrix[row][r]:
                while l <= r:
                    mid_point = l + (r - l) // 2
                    if target > matrix[row][mid_point]:
                        l = mid_point + 1
                    elif target < matrix[row][mid_point]:
                        r = mid_point - 1
                    else:
                        return True
        
        return False

        