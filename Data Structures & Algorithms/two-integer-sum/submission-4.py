class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        follow = {}
        for i,v in enumerate(nums):
            df = target - v
            if df in follow:
                return [follow[df], i]
            else:
                follow[v] = i