new_list=[12,34,44,"om,2+5j",True,False,False]


#append ----->Last insert item in list
new_list.append("RTMSSU")
new_list.append(3)
new_list.append("2+5j")
 
print(new_list)

#inest item using insert function
new_list.insert(3,"kunal")
new_list.insert(0,True)
print(new_list)


#delete item form list remove(), pop()

new_list.remove(False)
print(new_list)

new_list.pop()
print(new_list)

del new_list
# print(new_list)

# sorting and searching in list
mylist=[12,13,56,78,88,34,0,4]
m1=mylist.sort()
print(m1)
mylist.sort()
print(mylist)

mylist.sort(reverse=True)
print(mylist)

#searching in list
print(88 in mylist)

