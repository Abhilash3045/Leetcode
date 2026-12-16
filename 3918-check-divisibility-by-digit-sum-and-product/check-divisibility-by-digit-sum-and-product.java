class Solution {
    public boolean checkDivisibility(int n) {
        int nn = n;
        int sum = 0;
        int product = 1;
        while(n>0){
            int t=n%10;
            sum+=t;
            product*=t;
            n/=10;
        }
        return (nn%(sum+product))==0;
    }
}