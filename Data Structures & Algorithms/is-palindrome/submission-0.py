import string
class Solution:

    def isPalindrome(self, s: str) -> bool:
        alpha = set(string.ascii_letters + string.digits)
        i = 0 
        j = len(s) - 1

        while i < j: 
            print (s[i], s[j])
            if s[i] not in alpha: 
                i += 1
            elif s[j] not in alpha: 
                j -=1
            elif s[j].lower() != s[i].lower():
                return False 
            else:
                i += 1
                j -= 1
        return True