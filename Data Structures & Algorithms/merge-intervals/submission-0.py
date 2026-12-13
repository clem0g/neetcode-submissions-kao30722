class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x : x[0])
        res = [intervals[0]]

        for start, end in intervals[1:]:
            LastEnd = res[-1][1]

            if start <= LastEnd:
                LastEnd = max(LastEnd,end)
                res[-1][1] = LastEnd
            else:
                res.append([start,end])
        return res

        