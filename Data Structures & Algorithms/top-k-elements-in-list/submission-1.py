class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        temp = {}
        for cur in nums:
            if cur in temp: 
                temp[cur] += 1
            else: 
                temp[cur] = 1
        temp = sorted(temp, key = temp.get, reverse = True)
        temp2 = 0
        toreturn = []
        for elem in temp: 
            if temp2 < k:
                toreturn.append(elem)
                temp2 += 1
            else: 
                return toreturn
        return toreturn 



        
