class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        
        """ brute force

        len_nums = len(nums)
        ans = []

        for i in range(2):
            for i in range(len_nums):
                ans.append(nums[i])
        return ans
        """
        #more optimized
        ans=nums
        for i in range(len(nums)):
            ans.append(nums[i])
        return ans
            
