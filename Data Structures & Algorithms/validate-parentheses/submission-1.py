class Solution:
    def isValid(self, s: str) -> bool:
      stack = []

      pairs = {
        '}': '{',
        ')': '(',
        ']': '[',
      }

      for elem in s: 
        if elem in '[({':
            stack.append(elem)
        else: 
            if len(stack) > 0 and pairs.get(elem) == stack[-1]:
                stack.pop()
            else: 
                return False
      if len(stack) != 0: 
        return False
        
      return True
        

