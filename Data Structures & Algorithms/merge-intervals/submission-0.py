class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals=sorted(intervals)
        merged=[]
        for interval in intervals:
            start,end=interval
            if merged and start<=merged[-1][1]:
                merged[-1][1]=max(merged[-1][1],end)
            else:
                merged.append(interval)
        return merged


        