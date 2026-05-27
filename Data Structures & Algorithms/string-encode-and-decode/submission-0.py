'''
encode needs to:
- take list of strs
- put it into str
- preserve info

decode needs to:
- take str
- put it into list of strings
- preserve info

How to preserve info
- add a delimeter inbetween words
- delimeter is length of word followed by #
- length of word tells us how much to grab to put it screen
- # tells us that this is a length delimeter
'''



class Solution:

    def encode(self, strs: List[str]) -> str:
        out = ""

        for string in strs:
            out += str(len(string)) + "#" + string

        return out

    def decode(self, s: str) -> List[str]:
        out, i = [], 0

        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            out.append(s[j+1:j+1+length])
            i = j+1+length
        
        return out

