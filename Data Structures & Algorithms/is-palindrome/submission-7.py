class Solution:
    def isPalindrome(self, s: str) -> bool:
        valid = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

        left = 0
        right = len(s) - 1
        ver = 0
        s = s.lower()
        if len(s) == 1:
            return True
        while left <= right:
            if s[left] not in valid:
                # print("ran3")
                left += 1
            if s[right] not in valid:
                # print("ran4")
                right -= 1
            # print(f's[left]:{s[left]} s[right]:{s[right]}')
            if left >= 0 and s[left] == s[right] and s[left] in valid and s[right] in valid:
                # print("ran1")
                left += 1
                right -= 1
            elif s[left] != s[right] and s[left] in valid and s[right] in valid:
                # print("ran2")
                return False
                
            

            
        return True

