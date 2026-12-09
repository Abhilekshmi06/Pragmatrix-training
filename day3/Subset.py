class SubsetClass:
    def ops(self, index, nums, curr, result):


        result.append(curr.copy())
        for i in range(index, len(nums)):
            curr.append(nums[i])
            self.ops(i + 1, nums, curr, result)
            curr.pop()
    def subsets(self, nums):
        result = []
        curr = []
        self.ops(0, nums, curr, result)
        return result
obj = SubsetClass()
nums = [1, 2, 3]
print(obj.subsets(nums))