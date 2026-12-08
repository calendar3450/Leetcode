class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        ans = []

        def backtracking(length,start,cur):
            if length == k:
                ans.append(cur.copy())
                return

            for i in range(start,n+1):
                cur.append(i)
                backtracking(length +1, i+1, cur)
                cur.pop()
            
        
        backtracking(0,1,[])

        return ans