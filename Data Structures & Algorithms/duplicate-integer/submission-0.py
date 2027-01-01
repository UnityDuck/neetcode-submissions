class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        setter = set()

        for el in nums:
            setter.add(el)

        if len(setter) != len(nums):
            return True

        return False