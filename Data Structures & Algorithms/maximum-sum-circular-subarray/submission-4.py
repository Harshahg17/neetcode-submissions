class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        maxcursum=0
        mincursum=0
        maxsum=float('-inf')
        minsum=float('inf')
        totalsum=sum(nums)
        for num in nums:
            maxcursum+=num
            mincursum+=num
            maxsum=max(maxsum,maxcursum)
            minsum=min(minsum,mincursum)
            if maxcursum<0:
                maxcursum=0
            if mincursum>0:
                mincursum=0
        if maxsum<0:
            return maxsum
        return max(maxsum,totalsum-minsum)
            

            


