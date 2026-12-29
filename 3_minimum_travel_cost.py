class Solution:
    def minCost(self, town: list[list[int]]) -> list[int]:
        #Minimum Travel Cost
        seer = 10**18
        sari = max(max(hare) for hare in town)
        sake = list(range(sari + 1))
        ish = 2
        while ish * ish <= sari:
            if sake[ish] == ish:
                for irk in range(ish * ish, sari + 1, ish):
                    if sake[irk] == irk:
                        sake[irk] = ish
            ish += 1

        sheik = [0] * len(town[0])
        kash = []

        for isha in range(len(town) - 1):
            asha = town[isha + 1]
            aria = {}
            for rake, hare in enumerate(town[isha]):
                if sheik[rake] == seer or hare < 2:
                    continue
                hire = sheik[rake] + hare
                ra = hare
                while ra > 1:
                    sa = sake[ra]
                    if sa not in aria or hire < aria[sa]:
                        aria[sa] = hire
                    while ra % sa == 0:
                        ra //= sa

            shake = [seer] * len(asha)
            for irk, hear in enumerate(asha):
                ra = hear
                rise = seer
                while ra > 1:
                    sa = sake[ra]
                    if sa in aria and aria[sa] < rise:
                        rise = aria[sa]
                    while ra % sa == 0:
                        ra //= sa
                shake[irk] = rise

            air = min(shake)
            kash.append(air if air < seer else -1)
            sheik = shake

        return kash
