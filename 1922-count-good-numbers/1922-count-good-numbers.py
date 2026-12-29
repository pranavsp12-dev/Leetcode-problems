class Solution:
    def countGoodNumbers(self, n: int) -> int:
        mod=10**9+7
        def pow(a,b):
            if b==0:
                return 1
            half=pow(a,b//2)
            if b%2==0:
                return (half*half)%mod
            else:
                return (a*half*half)%mod
        even=(n+1)//2
        odd=n//2
        return(pow(5,even)*pow(4,odd))%mod
        