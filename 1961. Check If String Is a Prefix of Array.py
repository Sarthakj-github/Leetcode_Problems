class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i, n = 0, len(s)

        for w in words:
            for ch in w:
                if i == n or s[i] != ch:
                    return False
                i += 1
            if i == n:
                return True

        return False
