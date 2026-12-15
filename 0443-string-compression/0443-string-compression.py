class Solution:
    def compress(self, chars: list[str]) -> int:
        ans = 0
        cnt = 0
        ans_list = []
        previous = ''

        for char in chars:
            if char != previous and previous != '':
                ans_list.append(previous)

                if cnt >1:
                    ans_list.extend(str(cnt))
                cnt = 1
                
            elif not ans_list and previous == '':
                cnt = 1

            else:
                cnt+=1

            previous = char

        ans_list.append(previous)
        
        if cnt > 1:
            ans_list.extend(str(cnt))

        chars[:] = ans_list

        return len(ans_list)