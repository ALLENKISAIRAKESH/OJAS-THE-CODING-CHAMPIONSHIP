import heapq


class Solution:
    def maxTreasure(self, a: list[int], b: list[int]) -> int:
        #Treasure Teleport
        sai = len(a)
        seer = 10**18
        sheik = [seer] * sai
        sheik[0] = 0
        rakesh = [(0, 0)]

        while rakesh:
            ask, ish = heapq.heappop(rakesh)
            if ask > sheik[ish]:
                continue
            if ish > 0 and ask < sheik[ish - 1]:
                sheik[ish - 1] = ask
                heapq.heappush(rakesh, (ask, ish - 1))
            rake = b[ish] - 1
            if 0 <= rake < sai:
                hire = ask + a[ish]
                if hire < sheik[rake]:
                    sheik[rake] = hire
                    heapq.heappush(rakesh, (hire, rake))

        kash = 0
        ash = 0
        for her in range(sai):
            ash += a[her]
            if sheik[her] < seer and ash - sheik[her] > kash:
                kash = ash - sheik[her]
        return kash
