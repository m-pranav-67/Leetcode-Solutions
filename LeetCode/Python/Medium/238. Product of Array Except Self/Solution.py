class Solution(object):
    def productExceptSelf(self, nums):
        n = len(nums)
        ans= [1]*n
        for i in range(n):
            pro=1
            for j in range(n):
                if i !=j:
                    pro *= nums[j]
            ans[i]=pro
        return ans
        
        