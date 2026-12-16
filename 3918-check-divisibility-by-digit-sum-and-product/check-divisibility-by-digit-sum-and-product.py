class Solution:
    def checkDivisibility(self, n: int) -> bool:
        c=[]; nn=n
        while n:
            c.append(n%10)
            n//=10
        s=0; p=1
        for i in c:
            s+=i
            p*=i
        return nn%(s+p)==0