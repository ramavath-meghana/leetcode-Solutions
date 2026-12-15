class Solution(object):
    def removeDuplicates(self, nums):
        e = 0

        for i in range(len(nums)):
            if e < 2 or nums[i] != nums[e-2]:
                nums[e] = nums[i]
                e += 1

        return e
