class Solution:
    def rob(self, nums: list[int]) -> int:
            n = len(nums)
            if n == 1:
                return nums[0]

            def rob(houses):
                n = len(houses)
                
                if n == 0:
                    return 0
                if n == 1:
                    return houses[0]

                dp =[0] *(n+1)
                dp[0] = houses[0]
                dp[1] = max(houses[0],houses[1])

                for i in range(2,n):
                    dp[i] = max(dp[i-1],dp[i-2]+houses[i])

                return max(dp)

        
            case1 = rob(nums[:-1])
            case2 = rob(nums[1:])

            return max(case1,case2)

            