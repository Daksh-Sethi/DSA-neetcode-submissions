class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_k = 0
        seen = set(nums)
        count = 1
        for i in range(len(nums)):
            j=i
            if nums[j]-1 not in seen:
                k = nums[j] + 1
                while k in seen:
                    k+=1
                    count+=1
                max_k = max(max_k,count)
                count = 1
        
        return max(max_k,count) if nums else 0
