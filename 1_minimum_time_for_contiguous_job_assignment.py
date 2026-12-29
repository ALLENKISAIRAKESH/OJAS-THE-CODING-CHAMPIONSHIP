class Solution:
    def minTime(self, arr: list[int], k: int, t: int) -> int:
        #Minimum Time for Contiguous Job Assignment
        sake = max(arr)
        if len(arr) <= k:
            return sake * t

        air = sake
        sea = sum(arr)
        while air < sea:
            era = air + (sea - air) // 2
            ask = 1
            ash = 0
            for her in arr:
                if ash + her <= era:
                    ash += her
                else:
                    ask += 1
                    ash = her
                    if ask > k:
                        break
            if ask <= k:
                sea = era
            else:
                air = era + 1
        return air * t
