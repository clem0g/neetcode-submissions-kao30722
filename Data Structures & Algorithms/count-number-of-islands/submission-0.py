class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        '''
        understand:
        we have 2x2 grid of numbers. 1 is land, 0 is water. Find the most amount of land togehter.

        only horizontal and vertical connections

        process:
        Input: grid = [
    ["0","1","1","1","0"],
    ["0","1","0","1","0"],
    ["1","1","0","0","0"],
    ["0","0","0","0","0"]
  ]
   bfs, dfs
        for every cell
        check if cell is in visited 
        when we find a 1
        do bfs

        add to queue
        for 1's on the queue
            check if left, right, top and down are in bounds
            check if we have visted any of the top, right, left and down 
            check left, right, top and down
            if we see another add it to the queue
            pop the number we just finshed checking
        keep checking until we no longer find a 1


        '''
        from collections import deque
        def bfs(nr,nc):
            q = deque()
            q.append((nr,nc))
            visit.add((nr,nc))

            directions = [[0,-1],[1,0],[0,1],[-1,0]]
            while q:
                r,c = q.popleft()
                for dr, dc in directions:
                    new_r = dr + r
                    new_c = dc + c

                    if (new_r in range(len(grid)) and
                    new_c in range(len(grid[0])) and
                    ((new_r,new_c)) not in visit and
                    grid[new_r][new_c] == "1"):
                        q.append((new_r,new_c))
                        visit.add((new_r,new_c))
                
                
        if not grid:
            return 0

        visit = set()
        n_row, n_col = len(grid), len(grid[0])
        island = 0

        for r in range(n_row):
            for c in range(n_col):
                if (r,c) not in visit and grid[r][c] == "1":
                    bfs(r,c)
                    island +=1
        return island


