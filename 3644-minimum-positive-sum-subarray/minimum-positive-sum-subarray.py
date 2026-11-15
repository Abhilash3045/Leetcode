class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        miny=float('inf')
        for i in range(l, r+1):
            a=0
            while a+i<=len(nums):
                temp=sum(nums[a:a+i])
                a+=1
                if temp>0:
                    miny=min(miny, temp)
        return miny if miny!=float('inf') else -1