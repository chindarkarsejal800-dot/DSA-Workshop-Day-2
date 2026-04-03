#wap to remove the duplicate
name = "sejalchindarkar"
newname = ""
for i in name:
    if i not in newname:
        newname += i

print(name)
print(newname)
