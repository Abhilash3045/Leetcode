class Solution:
    def secondHighest(self, s: str) -> int:
        largest=second=-1
        for i in s:
            if i.isdigit():
                i=int(i)

                if i>largest:
                    second=largest
                    largest=i
                elif i>second and i!=largest:
                    second=i
        return second