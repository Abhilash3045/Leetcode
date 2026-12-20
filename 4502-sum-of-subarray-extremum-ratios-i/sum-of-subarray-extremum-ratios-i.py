class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        s=0.0
        n=len(nums)
        for i in range(n):
            mx=nums[i]; mn=nums[i]
            for j in range(i, n):
                mx=max(mx, nums[j])
                mn=min(mn, nums[j])
                s+=mx/mn
        return s