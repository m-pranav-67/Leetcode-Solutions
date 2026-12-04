class Solution(object):
    def productExceptSelf(self, nums):
        n = len(nums)
        ans= [1]*n
        pro=1
        for i in range(n):
            ans[i]=pro
            pro=pro *nums[i]
        pro=1
        for j in range(n-1,-1,-1):
            ans[j]=ans[j]*pro
            pro = pro*nums[j]
        return ans
               