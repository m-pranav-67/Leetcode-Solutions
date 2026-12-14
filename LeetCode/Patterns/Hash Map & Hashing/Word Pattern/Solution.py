
class Solution(object):
    def wordPattern(self, pattern, s):
        wor = s.split()

        if len(pattern) != len(wor):
            return False

        for i in range(len(pattern)):
            if pattern.count(pattern[i]) != wor.count(wor[i]):
                return False

            for j in range(i + 1, len(pattern)):
                if pattern[i] == pattern[j]:
                    if wor[i] != wor[j]:
                        return False
                elif wor[i] == wor[j]:
                    return False

        return True
