class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mpp={}
        for i in range(len(nums)):
            if(nums[i] not in mpp):
                mpp[nums[i]]=+1
            else:
                return True
        return False