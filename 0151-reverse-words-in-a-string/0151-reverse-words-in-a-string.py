class Solution:
    def reverseWords(self, s: str) -> str:
        tmp = ''
        ans_list = []

        for ch in s:
            if ch == ' ':
                if tmp != '':
                    ans_list.append(tmp)
                    tmp = ''
            else:
                tmp+=ch
                
        if tmp != '':
            ans_list.append(tmp)

        ans_list.reverse()

        print(ans_list)
        return ' '.join(ans_list)
