class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 3:
            return n

        F = [1] * n
        B = [1] * n
        F[1] = 2
        B[n - 2] = 2

        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                F[i] = F[i - 1] + 1
            else:
                F[i] = 2

        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                B[i] = B[i + 1] + 1
            else:
                B[i] = 2

        ans = min(n, max(F) + 1)
        for i in range(1, n - 1):
            if (nums[i + 1] - nums[i - 1]) % 2 == 0:
                diff = (nums[i + 1] - nums[i - 1]) // 2
                left = F[i - 1] if i > 1 and nums[i - 1] - nums[i - 2] == diff else 1
                right = B[i + 1] if i + 2 < n and nums[i + 2] - nums[i + 1] == diff else 1
                ans = max(ans, left + 1 + right)

        return ans
