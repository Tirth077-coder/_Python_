"""
i = 1
while i <=5 :
  print(i)
  if(i==4):
    break
  i+=1

print("end")
"""
num = (1,4,9,16,25,36,49,64,81,100)
x = int(input("ENTER THE NUMBER : "))
i = 0
while i<len(num):
  if(num[i]== x):
    print("found at ",i)
    break
  else:
    print("FINDING....")
 
  i+=1
print("number found")