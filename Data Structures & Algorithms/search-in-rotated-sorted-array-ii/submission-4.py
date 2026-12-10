class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        min_idx = self.find_min_index(nums)

        left = self.binary_search(nums, target, 0, min_idx - 1)
        right = self.binary_search(nums, target, min_idx, len(nums) - 1)

        return left or right

    def find_min_index(self, nums):
        l, r = 0, len(nums) - 1

        while l < r:
            mid = (l + r) // 2

            if nums[mid] > nums[r]:
                l = mid + 1
            elif nums[mid] < nums[r]:
                r = mid
            else:
                r -= 1

        # Find the actual rotation boundary
        for i in range(1, len(nums)):
            if nums[i] < nums[i - 1]:
                return i

        return 0

    def binary_search(self, nums, target, l, r):
        while l <= r:
            mid = (l + r) // 2

            if nums[mid] == target:
                return True
            elif nums[mid] > target:
                r = mid - 1
            else:
                l = mid + 1

        return False
