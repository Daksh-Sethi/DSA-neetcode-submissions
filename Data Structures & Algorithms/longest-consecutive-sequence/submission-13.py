class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_k = 0
        seen = set(nums)

        for i in range(len(nums)):
            if nums[i] - 1 not in seen:
                count = 1
                k = nums[i] + 1

                while k in seen:
                    k += 1
                    count += 1

                max_k = max(max_k, count)

        return max_k