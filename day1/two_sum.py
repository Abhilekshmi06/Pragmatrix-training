class Solution(object):
    def twoSum(self,nums,target):
        seen={}
        n=len(nums)
        for i in range(n):
            for j in range(n):
               # if nums[i]+nums[j]==target:
               #     return[i,j]
               diff=target-nums[i]
               if diff in seen:
                   return[seen[diff],i]
               seen[nums[i]]=i
nums=[2,7,11,15]
target=9
s=Solution()
print(s.twoSum(nums,target))