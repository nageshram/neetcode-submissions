class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        minStk = []
        res = [0] * len(temperatures)
        for i in range(len(temperatures)):
            while minStk and temperatures[i] > temperatures[minStk[-1]]:
                topIdx = minStk.pop()
                res[topIdx] = i - topIdx
            minStk.append(i)
        return res

