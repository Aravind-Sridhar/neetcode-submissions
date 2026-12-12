class TimeMap:

    def __init__(self):
        self.dic = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.dic:
            self.dic[key] = []
        self.dic[key].append([timestamp, value])

    def get(self, key, timestamp):
        if key not in self.dic:
            return ""
        arr = self.dic[key]          # [(t, v), (t, v), ...] sorted by t
        lo, hi = 0, len(arr) - 1
        res = ""                     # stays "" if nothing is <= timestamp
        while lo <= hi:
            mid = (lo + hi) // 2
            if arr[mid][0] <= timestamp:
                res = arr[mid][1]            # this is a valid candidate
                lo = mid+1             # look for a LATER valid one
            else:
                hi = mid-1           # too late, go left
        return res

        
        
