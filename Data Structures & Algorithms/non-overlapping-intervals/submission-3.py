class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        res = 0 
        n = len(intervals)
        intervals.sort(key = lambda x: x[1])
        prevEnd = intervals[0][1]

        for i in range(1, n):
            if prevEnd > intervals[i][0]:
                res += 1
            else:
                prevEnd = intervals[i][1]

        return res
