public class Solution {
    public bool CheckDivisibility(int n) {
        int org=n;
        int sum=0;
        int product=1;
        while(n>0){
            int t = n%10;
            sum+=t;
            product*=t;
            n/=10;
        }
        return org%(sum+product)==0;
    }
}