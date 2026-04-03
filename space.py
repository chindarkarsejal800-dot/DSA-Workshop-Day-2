###WAP to count the number of words in a string
##Logic:Use loops to count spaces and words
##input:This is a sentence

a = "this is a my sentece"
count = 1
for i in a:
    if i == ' ':
        count+=1
print(count)
