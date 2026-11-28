class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        st = 0
        check = 0

        for i in s:
            for j in range(st,len(t)):
                if i == t[j]:
                    st = j+1
                    check +=1
                    break
        
        return len(s) == check
                