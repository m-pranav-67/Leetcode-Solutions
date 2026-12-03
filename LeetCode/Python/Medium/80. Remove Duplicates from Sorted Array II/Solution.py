class Solution(object):
    def removeDuplicates(self, nums):
        n = len(nums)
        if n<= 2:
            return n
        k =0
        c=0
        prev = None
        for i in range(n):
            if nums[i]== prev:
                c+=1
            else:
                c=1
                prev=nums[i]
            if c <=2:
                nums[k]=nums[i]
                k+=1
        return k
        