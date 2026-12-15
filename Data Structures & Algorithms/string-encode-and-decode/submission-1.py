class Solution:

    def encode(self, strs: List[str]) -> str:
        
        toPass = None
        for word in strs: 
            if toPass == None: 
                toPass = str(len(word)) + "#" + word 
            else:
                toPass = toPass +str(len(word)) + "#" + word
        print(toPass)

        if toPass == None:
             return "" 
        else:
            return toPass
            
    def decode(self, s: str) -> List[str]:
        
        toReturn = []
        counter = 0 
        j = 0

        while j < len(s):
            if s[j] == "#":
                toReturn.append(s[j+1:j + counter + 1])

                
                j = j + counter + 1 
                counter = 0 
                
            else: 
                counter = counter * 10 + int(s[j])
                j += 1 
        return toReturn 