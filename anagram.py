#WAP to check if two strings are anagraams of each other
#logic:check if the characters counts in both strings are the same.
#anagram-same string and count
#input="listen" and Silent

str1="listen"
str2="silent"

# check by sorting
if sorted(str1) == sorted(str2):
    print("Anagrams")
else:
    print("Not Anagrams")
