class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        direction = [(0,1),(0,-1),(1,0),(-1,0)]
        checked = [[False]*col for i in range(row)]

        ans = 0

        for r in range(row):
            for c in range(col):

                if grid[r][c] == 1:

                    for dr,dc in direction:
                        nr = dr +r
                        nc = dc +c

                        if nr>=row or nr<0 or nc >= col or nc <0:
                            ans +=1

                        elif grid[nr][nc] == 0:
                            ans +=1

        return ans


