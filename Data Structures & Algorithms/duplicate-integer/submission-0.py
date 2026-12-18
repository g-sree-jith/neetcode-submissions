class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num_set = len(nums)
        return len(set(nums))!= num_set
        