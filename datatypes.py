mylist = ["prashant","ashish","Komal","ankush","ashish",77,"sandip",60,52,"prashant"]

#print(mylist)
#print(type(mylist))
#print(mylist[0])
#print(mylist[1])
#print(mylist[2])
#print(mylist[-1])     # last element
##print(mylist[:5])     # first 5 elements
#print(mylist[1:])     # from index 1 to end
#print(mylist[1:8:5])  # step slicing
#print(mylist[:])      # full list
#print(mylist[::-1])   # reverse list

#if "ankush" in mylist:
     #print("yes")
#else:
     #print("no")


#mylist.append('harsh')
#mylist.append('laxman')
#print(mylist)


mylist.insert(1,"sanket")
print(mylist)

mylist.remove("sandip")
print(mylist)

newlist=mylist.copy()#cloning
print(newlist)


