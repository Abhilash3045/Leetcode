class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        b=len(nums)
        total=sum(nums)
        left_sum=result=0
        min_diff=float('inf')
        for i in range(b):
            left_sum+=nums[i]
            left_avg=left_sum//(i+1)
            right_avg=0
            if i<b-1:
                right_avg=(total-left_sum)//(b-i-1)
            diff=abs(left_avg-right_avg)
            if diff==0: return i
            if diff<min_diff:
                min_diff=diff
                result=i
        return result