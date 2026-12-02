class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        answer = []
        n = len(nums1)

        for i in range(n):
            index = nums2.index(nums1[i])
            check = -1

            for j in range(index+1,len(nums2)):
                if nums1[i] < nums2[j]:
                    check = nums2[j]
                    break

            answer.append(check)
        
        return answer