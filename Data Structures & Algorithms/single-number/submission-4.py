class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        my_set = set()
        for n in nums:
            if n in my_set:
                my_set.remove(n)
            else:
                my_set.add(n)
        return next(iter(my_set))