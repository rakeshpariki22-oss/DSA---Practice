from collections import deque

class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        n = len(land)
        m = len(land[0])
        res = []

        def bfs(r: int, c: int) -> list[int]:
            q = deque([(r, c)])
            land[r][c] = 0
            max_r, max_c = r, c

            while q:
                cr, cc = q.popleft()
                if cr > max_r:
                    max_r = cr
                if cc > max_c:
                    max_c = cc

                for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                    if 0 <= nr < n and 0 <= nc < m and land[nr][nc] == 1:
                        land[nr][nc] = 0
                        q.append((nr, nc))

            return [r, c, max_r, max_c]

        for i in range(n):
            for j in range(m):
                if land[i][j] == 1:
                    res.append(bfs(i, j))

        return res