class Solution:
    def secondHighest(self, s: str) -> int:
        l=[]
        for i in s:
            if i.isdigit():
                i=int(i)
                if i not in l:
                    l.append(i)
        l.sort()
        return l[-2] if len(l)>1 else -1