class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]
        suffix = [1]
        output = []
        product = 1
        for i in range(1,len(nums)):
            product*=nums[i-1]
            prefix.append(product)
        product = 1
        for i in range(len(nums)-2,-1,-1):
            product*=nums[i+1]
            suffix.append(product)
        suffix = suffix[::-1]

        for i in range(len(nums)):
            output.append(prefix[i]*suffix[i])
        
        return output