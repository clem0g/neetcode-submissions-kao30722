class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        '''
        underestand:
        look through temps. count how many days till we find a warm temp. append to list. do this for every day.

        process:
        2 loop through evrything and count 

        optimal
        stack
    res = [0]*len(temp)
        [30,38,30,36,35,40,28]
        idx = 0
        pop of stack 30
           update count+=1
    if num on top of stack is bigger
        res[(count)
        count=0
    
    for i in temp[len(res) -1:]:
        res.appen

        for evry temp
        a
        '''
        36,30,40
        stack = []
        res = [0]*len(temperatures)
        for idx,temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                t,prev_idx = stack.pop()
                res[prev_idx] = idx - prev_idx
            stack.append((temp,idx))
        return res
    
            