#LIST FUNCTIONS

#1 ADD ONE ELEMENT ON THE END
lis = [4,3,7,6,9,1]
lis.append(77)
print(lis)

#2 SORTING IN ASCENDING ORDER
lis.sort()
print(lis)
#3 DESCENDING ORDER
lis.sort(reverse=True)
print(lis)
#4 REVERSE THE WHOLE LIST
list1 = ["a","b","c","d","e","f"]
list1.reverse()
print(list1)
#5 INSERT ANY ELEMENT
list1.insert(0,"aa")
print(list1)
#6 REMOVE THE FIRST OCCURANCE ELEMENT
list1.remove("a")
print(list1)
#7 REMOVES ELEMENT AT PARTICULAR INDEX
list1.pop(0)
print(list1)