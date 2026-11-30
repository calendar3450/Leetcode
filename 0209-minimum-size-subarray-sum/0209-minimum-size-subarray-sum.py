class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        l = 0

        if total < target:
            return 0
        elif total == target:
            return n
        
        total = 0
        answer = 9999999999

        for r in range(n):
            total += nums[r]
            
            while total >= target:
                answer = min(answer, r-l+1)
                total -=nums[l]
                l +=1

        if answer == 9999999999:
            return 0
        else:
            return answer