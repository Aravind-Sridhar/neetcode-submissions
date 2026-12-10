class Solution:
    def search(self, nums: List[int], target: int) -> int:
        min_idx = self.min_index(nums)
        left = self.binary_search(nums,0,min_idx-1,target)
        right = self.binary_search(nums,min_idx,len(nums)-1,target)

        if left==-1:
            return right
        else:
            return left

    def min_index(self,nums):
        l,r=0,len(nums)-1

        while l<r:
            mid = (l+r)//2

            if nums[mid]>nums[r]:
                l=mid+1
            else:
                r=mid
        return l
    
    def binary_search(self,nums,l,r,target):
        while l<=r:
            mid = (l+r)//2

            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                r=mid-1
            else:
                l=mid+1
        return -1