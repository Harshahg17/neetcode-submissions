class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mpp={}
        for i in range(len(nums)):
            needed=target-nums[i]
            if needed in mpp:
                return [mpp[needed],i]
            mpp[nums[i]]=i
        return []