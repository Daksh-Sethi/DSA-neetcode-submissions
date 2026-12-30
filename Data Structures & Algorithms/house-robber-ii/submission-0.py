class Solution:
    def rob(self, nums: List[int]) -> int:

        n = len(nums)

        if n == 1:
            return nums[0]

        if n == 2:
            return max(nums[0], nums[1])

        def solve(start, end):

            dp = [0] * (end - start + 1)

            dp[0] = nums[start]

            if start + 1 <= end:
                dp[1] = max(nums[start], nums[start + 1])

            for i in range(2, len(dp)):
                dp[i] = max(
                    dp[i - 1],
                    dp[i - 2] + nums[start + i]
                )

            return dp[-1]

        case1 = solve(0, n - 2)
        case2 = solve(1, n - 1)

        return max(case1, case2)