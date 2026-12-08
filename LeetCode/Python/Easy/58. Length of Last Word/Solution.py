class Solution(object):
    def lengthOfLastWord(self, s):
        wor = s.split()
        return len(wor[-1])