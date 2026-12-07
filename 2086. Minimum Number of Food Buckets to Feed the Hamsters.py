class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        H, c = list(hamsters), 0
        for i, x in enumerate(H):
            if x == 'H':
                if i and H[i - 1] == 'F': 
                    continue
                if i + 1 < len(H) and H[i + 1] == '.': 
                    H[i + 1] = 'F'
                elif i and H[i - 1] == '.': 
                    H[i - 1] = 'F'
                else: 
                    return -1
                c += 1
        return c
