from collections import Counter
class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        dic = Counter(nums)
        n = len(nums)
        res = []
        for key in dic.keys():
            if dic[key] > n/3:
                res.append(key)

        return res