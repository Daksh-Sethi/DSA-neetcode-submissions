class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}
        for s in strs:
            sort = ''.join(sorted(s))
            if sort in hashmap:
                hashmap[sort].append(s)
            else:
                hashmap[sort] = [s]
        
        return list(hashmap.values())
