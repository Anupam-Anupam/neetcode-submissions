class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:


        res = []



        def backtrack(i, parts):
            if len(parts) == 4:
                if i == len(s):
                    res.append(".".join(parts))
                return

            for end in range(i, min(i+3, len(s))):
                segment = s[i:end+1]

                if len(segment) > 1 and segment[0] == "0":
                    continue
                
                if int(segment) > 255:
                    continue

                parts.append(segment)
                backtrack(end + 1, parts)
                parts.pop()

    
        backtrack(0, [])
            
        return res






        