from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1)
        n2 = len(s2)
        sortedS1 = sorted(s1)

        for l in range(n2-n+1):
            tmp = s2[l:l+n]
            if sorted(tmp) == sortedS1:
                return True

        return False

