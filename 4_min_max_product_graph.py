class Solution:
    def minmaxDifference(self, n: int) -> int:
        #Min-Max Product Graph
        shri = 10**9 + 7
        if n < 3:
            return 0
        sari = n % 3
        if sari == 0:
            risk = n // 3
        elif sari == 2:
            risk = (n - 2) // 3
        else:
            risk = (n - 4) // 3 + 4
        return risk % shri
