class Solution(object):
    def nextGreatestLetter(self, letters, target):
        res = ""

        for letter in letters:
            if letter > target:
                if res == "" or letter < res:
                    res = letter

        if res == "":
            return letters[0]

        return res