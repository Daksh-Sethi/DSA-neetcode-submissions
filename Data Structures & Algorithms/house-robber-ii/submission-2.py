class Solution:
    def rob(self, nums: List[int]) -> int:

        n = len(nums)

        if n == 1:
            return nums[0]

        def solve(start, end):

            dp = {}

            def helper(i):

                if i > end:
                    return 0

                if i in dp:
                    return dp[i]

                # Choice 1: Rob current house
                rob = nums[i] + helper(i + 2)

                # Choice 2: Skip current house
                skip = helper(i + 1)

                dp[i] = max(rob, skip)

                return dp[i]

            return helper(start)

        case1 = solve(0, n - 2)
        case2 = solve(1, n - 1)

        return max(case1, case2)