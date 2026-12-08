from collections import Counter
class Solution:
    def reorganizeString(self, s: str) -> str:
        cnt = Counter(s)
        ans = ""

        while len(ans) < len(s):
            selected = ""
            max_cnt = 0

            for ch in cnt:
                if cnt[ch] <= 0:
                    continue
                
                if ans and ans[-1] ==ch:
                    continue

                if cnt[ch] > max_cnt:
                    selected = ch
                    max_cnt = cnt[ch]

            if selected == "":
                return ""

            ans += selected
            cnt[selected] -=1          
        
        return ans
