class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for word in strs: 
            temp = list(word)
            temp.sort()
            temp = tuple(temp)
            if temp in anagrams: 
                anagrams[temp].append(word)
            else: 
                anagrams[temp] = [word]
        return list(anagrams.values())
                