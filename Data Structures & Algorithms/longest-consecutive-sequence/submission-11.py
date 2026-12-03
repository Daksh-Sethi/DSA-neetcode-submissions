class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        max_k = 0
        k=1
        for i in range(1,len(nums)):
            if nums[i] == nums[i-1]+1:
                k+=1
            elif nums[i]==nums[i-1]:
                continue
            elif max_k<k:
                max_k=k
                k=1
            else:
                k=1
        return max(max_k, k) if nums else 0