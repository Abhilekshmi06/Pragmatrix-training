class Solution:
    def leet2520(self,n):
        
        count=0
        newn=n
        
        while newn>0:
            lastDigit= newn%10
            if n%lastDigit==0:
                count+= 1
            newn//=10
            
        return count
        
n= int(input("Enter a number: "))        

obj = Solution()
print(obj.leet2520(n)) 