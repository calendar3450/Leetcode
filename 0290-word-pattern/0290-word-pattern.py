from collections import defaultdict
class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        n = len(pattern)
        list_s = s.split(' ')
        used= set()
        diction = defaultdict(str)

        if n != len(list_s):
            return False
            
        for i in range(n):
            if diction[pattern[i]]:

                if diction[pattern[i]] != list_s[i]:
                    return False

            else:
                if list_s[i] in used:
                    return False

                used.add(list_s[i])
                diction[pattern[i]] = list_s[i]

        
        return True

        
