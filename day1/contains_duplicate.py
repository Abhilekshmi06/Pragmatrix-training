class Solution(object):
    def containsDuplicate(self,nums):
        freq={}
        for num in nums:
            if num in freq:
                return True
            freq[num]=1
        return False
nums=[1,1,1,3,3,4,3,2,4]
s=Solution()
print(s.containsDuplicate(nums))