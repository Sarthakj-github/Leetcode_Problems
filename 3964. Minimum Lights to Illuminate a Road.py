class Solution:
    def minLights(self, lights: list[int]) -> int:
        S = []
        n = len(lights)
        for i in range(n):
            if lights[i] == 0:
                if not S or S[-1][1] == 0 or S[-1][0] < i:
                    S.append((i, 0))
            else:
                a, b = max(0, i - lights[i]), min(n - 1, i + lights[i])
                while S:
                    x, y = S[-1]
                    if y == 0:
                        if a <= x:
                            S.pop()
                        else:
                            break
                    else:
                        b = max(S.pop()[0], b)
                S.append((b, 1))

        j = -1
        c = 0
        for a, b in S:
            if b == 0 and j < a:
                c += 1
                j = max(j, a + 2)
            else:
                j = max(j, a - 1)
        return c
