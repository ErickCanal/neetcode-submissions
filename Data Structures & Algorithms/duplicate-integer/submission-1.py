class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dupp = set()
        for i in nums:
            if i in dupp:
                return True
            else:
                dupp.add(i)
        return False
        