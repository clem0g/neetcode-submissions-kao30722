class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        '''
        understand:
        0 representing an empty cell
        1 representing a fresh fruit
        2 representing a rotten fruit

        rule
        Every minute, if a fresh fruit is horizontally or       vertically adjacent to a rotten fruit, then the fresh fruit also becomes rotten.

        

        ibjective:
        the minimum number of minutes that must elapse until there are zero fresh fruits remaining. If this state is impossible within the grid, return -1.

        impossible states:
        no fruits in grid - if stament 
        no rotten fruites in the grid - seen is empty 
        if the rotten fruit is not adjacent to any fresh fruit. -if count is zero

        process:
        how many iterations of bfs will it take to cover grid
        bfs

        count

        for evry cell in grid:
            if cell is = 2 
            bfs(count, r,c)

        seen
        bfs
        add to seen
        add to queeu
        q = of fruits adjacent
        list directions
        while q:
            for _ in directions
                dr = d+r
                dc = d + c
                if direction avaiable, if not in visit, if it is a 1
                then add to seen and add to queue
                count +=1 


                impossible states:
        no fruits in grid - if stament 
        no rotten fruites in the grid - seen is empty 
        if the rotten fruit is not adjacent to any fresh fruit. -if count is zero

        '''
        from collections import deque

        if not grid:
            return 0

        rows,cols = len(grid), len(grid[0])

        def bfs(q: deque, fruits: int) -> tuple:
            directions = [[0,1],[0,-1],[1,0],[-1,0]]
            minutes = 0
            
            while q and fruits > 0:
                for _ in range(len(q)):
                    rot_r,rot_c = q.popleft()
                    for dr,dc in directions:
                        new_r = rot_r +dr
                        new_c = rot_c +dc
                        if(new_r in range(rows) and
                        new_c in range(cols) and
                        (new_r,new_c) not in seen and
                        grid[new_r][new_c] == 1):
                            q.append((new_r,new_c))
                            seen.add((new_r,new_c))
                            fruits -=1
                minutes += 1
            return (minutes,fruits)   

        fruits = 0
        q = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2: 
                    q.append((r,c))
                if grid[r][c] == 1:
                    fruits +=1
        seen = set(q)
        minutes,fruits = bfs(q, fruits)

        if fruits > 0:
            return -1 
        else:
            return minutes





       