class Solution:
    def adddig(self,n):
        
        while n>=10:
            total=0
            while n>0:
                lastDigit= n%10
                total+=lastDigit
                n//=10
            n=total
            
        return n
        
n= int(input("Enter a number: "))        

obj = Solution()
print(obj.adddig(n)) 