class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort(reverse = True)
        s.sort(reverse = True)
        ans = 0 
        n = len(g)
        n_s = len(s)
        c_point = 0

        if len(s) == 0:
            return 0

        for i in range(n):
            if g[i] <= s[c_point]:
                c_point +=1
                ans +=1
                
                if c_point >= n_s:
                    break
        
        return ans