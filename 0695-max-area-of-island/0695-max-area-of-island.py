class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        ans = 0

        checked = [[False] * col for _ in range(row)]

        def DFS(r, c):
            checked[r][c] = True
            cur_area = 1

            direction = [(1, 0), (-1, 0), (0, 1), (0, -1)]

            for dr, dc in direction:
                nr = dr + r
                nc = dc + c

                if 0 <= nr < row and 0 <= nc < col:
                    if not checked[nr][nc] and grid[nr][nc] == 1:
                        cur_area += DFS(nr, nc)

            return cur_area

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 1 and not checked[r][c]:
                    cur_area = DFS(r, c)
                    ans = max(ans, cur_area)

        return ans
                
