class Solution(object):
    def moveZeroes(self, nums):
        n = len(nums)
        non_zero_index = 0

        for i in range(n) :
            if nums[i] != 0 :
                nums[non_zero_index] = nums[i]
                non_zero_index += 1
        for j in range(non_zero_index, n) :
            nums[j] = 0