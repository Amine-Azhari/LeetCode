class Solution(object):
    def twoSum(self, nums, target):
        n = len(nums)
        l = [(x,y) for x,y in enumerate(nums)]
        nums = sorted(l, key=lambda x:x[1])

        i = 0
        j = n - 1 

        while (i<n and j>0) :
            s = nums[i][1] + nums[j][1]
            if s == target :
                return nums[i][0], nums[j][0]
            elif s>target :
                j-=1
            else : i+=1
    
        