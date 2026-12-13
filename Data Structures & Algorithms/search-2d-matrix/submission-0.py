class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]: return False
        num_rows, num_cols = len(matrix), len(matrix[0])
        lo, hi = 0, (num_rows * num_cols) - 1

        while lo <= hi:
            mid = lo + (hi - lo) // 2
            mid_val = matrix[mid // num_cols][mid % num_cols]
            if mid_val == target:
                return True
            elif mid_val < target:
                lo = mid + 1
            else:
                hi = mid - 1
        
        return False