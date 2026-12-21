#WAP TO CHECK IF A LIST CONTAINS A PALINDROME OF ELEMENTS 

list1 = [1,2,3,2,1]

copy_list1 = list1.copy()
copy_list1.reverse()

if list1 == copy_list1:
  print("PALINDROME")
else:
  print("NOT A PALINDROME")