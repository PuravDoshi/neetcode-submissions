class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        low_out = 0
        high_out = rows - 1
        while low_out <= high_out:
            mid_out = (low_out + high_out) // 2
            if target >= matrix[mid_out][0] and target <= matrix[mid_out][cols - 1]:
                temp = matrix[mid_out]
                low_in = 0
                high_in = cols - 1
                while low_in <= high_in:
                    mid_in = (low_in + high_in) // 2
                    if temp[mid_in] == target:
                        return True
                    elif temp[mid_in] < target:
                        low_in = low_in + 1
                    else:
                        high_in = high_in -1
                return False
            elif target < matrix[mid_out][0]:
                high_out = mid_out - 1
            else:
                low_out = mid_out + 1
        return False