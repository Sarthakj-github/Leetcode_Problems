class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x, y):
            return (x * y) // math.gcd(x, y)
        
        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        i, j = min(a, b, c), 2 * 10**9
        res = j

        while i <= j:
            k = (i + j) // 2
            s = k // a + k // b + k // c - k // ab - k // bc - k // ac + k // abc
            
            if s >= n:
                res = k
                j = k - 1
            else:
                i = k + 1  
                
        return res
