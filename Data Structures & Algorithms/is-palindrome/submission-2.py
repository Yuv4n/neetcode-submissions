class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        s_ = s.lower()
        string = ""

        for char in s_:
            if char.isalnum():
                string += char
        print(string)

        for i in range((len(string)+1)//2):
            left = (len(string)-1) // 2
            right = len(string) // 2
            print(string[left - i], string[right + i], i)
            if string[left - i] != string[right + i]:
                return False
        
        return True