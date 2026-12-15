class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        self.nums = nums
        seen = set()
        for num in self.nums:
            if num in seen:
                return True
            else:
                seen.add(num) 
        return False