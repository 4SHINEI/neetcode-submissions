class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        new_string = ""
        for char in s:
            if char.isalnum():
                new_string += char
            else: 
                new_string = new_string

        reversed_string = new_string[::-1]
        new_string = new_string.lower()
        reversed_string = reversed_string.lower()
        print(new_string)
        print(reversed_string)

        valid = True
        for i in range(len(new_string)):
            if new_string[i] != reversed_string[i]:
                valid = False

        return valid