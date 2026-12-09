class Solution(object):
    def climbStairs(self, n):
        a = 1
        b = 1

        for i in range(n):
            a, b = b, a + b

        return a

# Main program
n = int(input("Enter number of stairs: "))

obj = Solution()
result = obj.climbStairs(n)

print("Number of ways:", result)