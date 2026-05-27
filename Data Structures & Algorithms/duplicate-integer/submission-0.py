class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen_items = []
        for i in nums:
            if i in seen_items:
                return True
            seen_items.append(i)
        return False