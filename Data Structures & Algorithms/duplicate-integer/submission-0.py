class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        arr_seen = set()
        for i in range(len(nums)):
            if (nums[i] in arr_seen ):
                return True
            else: 
                arr_seen.add(nums[i])
        return False

