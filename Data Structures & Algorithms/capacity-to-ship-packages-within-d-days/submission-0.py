class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l,r = max(weights), sum(weights)

        while l<=r:
            mid = (l+r)//2

            if self.days_needed(mid,weights) <= days:
                r= mid-1
            else:
                l = mid+1
        
        return l
    
    def days_needed(self, cap, weights):
        day_count, load = 1, 0
        for w in weights:
            if load + w > cap:
                load = w
                day_count+=1
            else:
                load+=w
        return day_count