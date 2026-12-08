public class Solution
{
    public int MinimumAverageDifference(int[] nums)
    {
        int b = nums.Length;
        long total = 0;

        foreach (int num in nums)
        {
            total += num;
        }

        int result = 0;
        long left_sum = 0;
        long min_diff = long.MaxValue;

        for (int i = 0; i < b; i++)
        {
            left_sum += nums[i];

            long left_avg = left_sum / (i + 1);

            long right_avg = 0;

            if (i == b - 1)
            {
                right_avg = 0;
            }
            else
            {
                right_avg = (total - left_sum) / (b - i - 1);
            }

            long diff = Math.Abs(right_avg - left_avg);

            if (diff < min_diff)
            {
                min_diff = diff;
                result = i;
            }
        }

        return result;
    }
}