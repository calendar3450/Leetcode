class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        nums2 = nums + nums
        n = len(nums2)
        stack = []
        diction = {}
        answer = []

        for i in range(n):
            while stack and nums2[stack[-1]] < nums2[i]:
                p = stack.pop()
                diction[p] = nums2[i]
            
            stack.append(i)

        for i in range(n//2):
            answer.append(diction.get(i,-1))

        return answer