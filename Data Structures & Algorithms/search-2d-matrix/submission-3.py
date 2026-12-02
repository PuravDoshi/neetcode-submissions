class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = len(matrix)
        col = len(matrix[0])
        l_out = 0
        r_out = row - 1
        mid_out = 0
        while l_out <= r_out:
            mid_out = (l_out + r_out) // 2
            if target >= matrix[mid_out][0] and target <= matrix[mid_out][col - 1]:
                temp = matrix[mid_out]
                l_in = 0
                r_in = col - 1
                mid_in = 0
                while l_in <= r_in:
                    mid_in = (l_in + r_in) // 2
                    if temp[mid_in] == target:
                        return True
                    elif temp[mid_in] < target:
                        l_in = mid_in + 1
                    else:
                        r_in = mid_in -1
                return False
            elif target > matrix[mid_out][col - 1]:
                l_out = mid_out + 1
            else:
                r_out = mid_out - 1
        return False