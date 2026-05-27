'''
we can use a hash table with ascii values 0-25

anagrams have the same letters and the same number of letters

for every word we increment list[ascii value]
[act cat ][pots tops ]
[0,0,0,0,0,0,0,0,0,0,0]
'''

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        out = defaultdict(list)
        for i in strs:
            letters = [0] * 26
            for j in i:
                letters[ord(j) - ord('a')] += 1
            out[tuple(letters)].append(i)
        
        return list(out.values())