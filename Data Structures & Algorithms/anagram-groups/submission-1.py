'''
We know words are anagram if they have same freq of chars 

We can know this by 
- bucket list where list[0] = number of a's, list[1] = number of b's etc.
- dict, where dict['a'] = # of a's
- sorted string

For each str we can do one of the above (sorted string) and add it to dict as a list of strs
return joined dict when we're done
'''
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        anagrams = defaultdict(list)
        
        for s in strs:
            anagrams[str(sorted(s))].append(s)
        
        return list(anagrams.values())

        



        