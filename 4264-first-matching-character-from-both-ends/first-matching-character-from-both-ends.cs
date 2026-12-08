public class Solution
{
    public int FirstMatchingIndex(string s)
    {
        string r = new string(s.Reverse().ToArray());

        for (int i = 0; i < s.Length; i++)
        {
            if (s[i] == r[i])
            {
                return i;
            }
        }

        return -1;
    }
}