class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(n, 6)
        presses = min(presses, 4)

        a, b, c, d, s = 0, 0, 0, 0, 0
        for i in range(1, n + 1):
            s = (s << 1) + 1
            a, b, c, d = a << 1, b << 1, c << 1, d << 1
            a += 1
            if i % 2 == 0:
                b += 1
            else:
                c += 1
            if i % 3 == 1:
                d += 1

        D = {}
        def trav(i, s):
            if i == 0:
                return {s}
            if (i, s) not in D:
                D[(i, s)] = (
                    trav(i - 1, s ^ a)
                    | trav(i - 1, s ^ b)
                    | trav(i - 1, s ^ c)
                    | trav(i - 1, s ^ d)
                )
            return D[(i, s)]

        return len(trav(presses, s))
