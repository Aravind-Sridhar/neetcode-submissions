class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        idx = self.grid_idx(matrix, target)

        if idx ==-1:
            return False

        return self.binary_search(matrix,target,idx)

    def grid_idx(self, matrix, target):
        # returns the index the row which contains the closest to the target val
        l,r = 0, len(matrix)-1

        while l <= r:
            mid = (l+r)//2

            if matrix[mid][0] <= target <= matrix[mid][-1]:
                return mid
            elif matrix[mid][0] > target:
                r=mid-1
            else:
                l = mid+1
        return -1
    
    def binary_search(self,matrix,target,idx):
        l,r = 0, len(matrix[0])-1

        while l<=r:
            mid = (l+r)//2

            if matrix[idx][mid] == target:
                return True
            elif matrix[idx][mid] > target:
                r= mid-1
            else:
                l = mid+1
        return False