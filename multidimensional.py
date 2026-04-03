# mylist = [["prashant", "jha"], ['85.65'], [445009, "yyy"]]
# print("example of multideminsional list: ")
# print(mylist)

# print(mylist[0][0])  #prashant
# print(mylist[0][1])   #jha
# print(mylist[1][0])   #85.65
# print(mylist[2][0])   #445009
# print(mylist[2][1])   #yyy


# col    0       1
# 0= [prshant,  jha]
# 1 =[85.65]
# 2= [445009,    yyy]


# list1=["sneha", "bhalekar"]
# # print(list1*2)   #for the repeatation

# list2=[50,25.90]
# print(list1+list2)

# list2 =[50, 25.60, 'sneha']
# del list2[2]
# print (list2)

#list2 =[50, 25.60, 'sneha'] #it only clear the value list remain that it is
#list2.clear()
#print(list2)

#name="prashant" #str
#print(name)
#myname=list(name)#typecasting
#print(myname)
#we have used list constructor

#mylist=[40,30,20,10]
#mylist.reverse()
#print(mylist)

##print(reversed(mylist))
#mylist.sort()
#print(mylist)
#print(sort(mylist))

list=[44,22,77,0,9,88]
newlist=list #assigning the address
print(id(list))
print(id(newlist))
list[0]=34#prashant
print(list)
print(newlist)

