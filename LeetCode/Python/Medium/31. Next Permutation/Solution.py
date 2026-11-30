from itertools import permutations
class Solution(object):
    def nextPermutation(self, nums):
        all_perm = sorted(set(permutations(nums)))
        curr=tuple(nums)
        idx=all_perm.index(curr)
        if idx==len(all_perm)-1:
            nums[:]=all_perm[0]
        else:
            nums[:]=all_perm[idx+1]
        
        