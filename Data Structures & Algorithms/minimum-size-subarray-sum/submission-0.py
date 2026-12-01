class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        start = 0
        n = len(nums)
        smallest = float('inf')
        curr_sum, curr_len = 0,0

        for end in range(n):
            curr_sum +=nums[end]

            while curr_sum>=target:
                curr_len = end-start + 1
                if curr_len < smallest:
                    smallest = curr_len
                curr_sum-=nums[start]
                start+=1

        
        if smallest == float('inf'):
            return 0
        
        return smallest
