class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        for i in range(len(word)):
            if word[i]==ch:
                a=word[i::-1]
                b=word[i+1:]
                c=a+b
                return c
        else:
            return word
