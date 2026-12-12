class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        '''
        Input: grid = [
  [0,1,1,0,1],
  [1,0,1,0,1],
  [0,1,1,0,1],
  [0,1,0,0,1]
]
        understand:
        look grid, look for ones connected to gether horizontally and veritically, count them, eveluate the max.

        process:
        bfs, dfs
        bfs

        for every cell:
            check if it is visted and a 1:
                run bfs(max, row, col)
                if count > max:
                    max = count
        return max


        bfs:
            make a queue (keeps our 1's we haven't done bfs in)
            count = 0
            while queue exist:
                pop th number  and store the vaules
                check if all directions are avialble and
                if i have visted them
                and if they are 1:
                    update the count
                    add to queue
                    mark them as visited

            
        '''
        from collections import deque
        def bfs(row: int ,col: int) -> int:
                q = deque()
                q.append((row,col))
                visit.add((row,col))

                count = 1
                directions = [[0,1],[0,-1],[1,0],[-1,0]]
                while q:
                    curr_r,curr_c = q.popleft()
                    for dr,dc in directions:
                        n_row = dr + curr_r
                        n_col = dc + curr_c

                        if (n_row in range(len(grid)) and
                        n_col in range(len(grid[0])) and
                        (n_row,n_col) not in visit and
                        grid[n_row][n_col] == 1):
                            q.append((n_row,n_col))
                            visit.add((n_row,n_col))
                            count += 1
                return count

        if not grid:
            return 0

        visit = set()
        rows, cols = len(grid), len(grid[0])
        max_area = 0

        for r in range(rows):
            for c in range(cols):
                if (r,c) not in visit and grid[r][c] == 1:
                    area = bfs(r,c)
                    if max_area < area:
                        max_area = area
        return max_area


                




        