class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        dic = {}

        for idx, val in enumerate(numbers):
            rem = target - val

            if val in dic:
                return [dic[val], idx+1]
            
            dic[rem] = idx+1
        