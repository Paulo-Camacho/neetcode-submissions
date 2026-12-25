class Solution:
    def isPalindrome(self, s: str) -> bool:
        # doing this again two pointer style to make sure that i actually understand
        s = s.lower()
        valid = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
        if len(s) == 1:
            return True
        left = 0
        right = len(s) - 1

        while left <= right:
            if s[left] not in valid:
                left += 1
            if s[right] not in valid:
                right -= 1
            if s[left] == s[right]:
                left += 1
                right -= 1
            elif s[left] != s[right] and s[left] in valid and s[right] in valid:
                # print(f's[left]{s[left]} s[right] {s[right]}')
                return False
        
        return True