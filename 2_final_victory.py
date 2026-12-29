class Solution:
    def minRemove(self, n: int, m: int, h: int, v: list[int]) -> int:
        #Final Victory 
        sai = 0
        ish = n - 1
        while ish >= 0:
            if v[ish] > h:
                sai = ish + 1
                break
            ish -= 1

        def hari(rish: int) -> bool:
            sakhi = 1
            heir = h
            seek = rish
            while seek < n:
                if heir > v[seek]:
                    heir -= v[seek]
                    seek += 1
                elif heir == v[seek]:
                    sakhi += 1
                    heir = h
                    seek += 1
                    if sakhi > m and seek < n:
                        return False
                else:
                    sakhi += 1
                    heir = h
                    if sakhi > m:
                        return False
            return True

        rakesh = n
        while sai < rakesh:
            kesh = sai + (rakesh - sai) // 2
            if hari(kesh):
                rakesh = kesh
            else:
                sai = kesh + 1
        return sai
