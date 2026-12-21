class Solution:
    def myAtoi(self, s: str) -> int:
        i=0
        n=len(s)
        while(i<n and s[i]==" "):
            i=i+1
        sign=1
        if (i<n and (s[i]=='-' or s[i]=='+')):
            if(s[i]=='-'):
                sign=-1
            i=i+1
        num=0
        while(i<n and s[i].isdigit()):
            digit=ord(s[i])-ord('0')
            num=10*num+digit
            i+=1
        num=num*sign
        l=-2**31
        r=2**31-1
        if num<l:
            num=l
        if num>r:
            num=r
        return num

        
            
        


        
        

        