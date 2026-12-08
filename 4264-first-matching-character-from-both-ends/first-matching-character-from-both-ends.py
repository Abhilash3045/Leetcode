class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        r=s[::-1]
        for i in range(len(s)):
            if s[i]==r[i]:
                return i
        return -1