class Solution:
    
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""
        start=0
        maxlen=0
        def findpal(left:int,right:int)->int:
            while left>=0 and right<len(s) and s[left]==s[right]:
                left-=1
                right+=1
            return right-left-1
        for i in range(len(s)):
            pal_odd=findpal(i,i) #odd
            pal_even=findpal(i,i+1)
            currlen=max(pal_odd,pal_even)
            if currlen>maxlen:
                maxlen=currlen
                start=i-(currlen-1)//2

        return s[start:start+maxlen]


        