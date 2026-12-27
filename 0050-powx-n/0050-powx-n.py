class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n==0:
            return 1
        if n<0:
            return 1/self.myPow(x,-n)
        half=self.myPow(x,n//2)
        out=1.0
        if n%2==0:
            out=half*half
        if n%2!=0:
            out=half*half*x
        return out

       
    