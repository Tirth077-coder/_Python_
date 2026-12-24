#PRINT NUMBER FROM 1 TO 100
"""
num = 1
while num<=100:
  print(num)
  num+=1
"""
#print number from 100 to 1
"""
num = 100
while num>=1:
  print(num)
  num-=1
  """

  #print multiplication table of n
"""
num = int(input("ENTER THE NUMBER : "))
i = 1
while i<=10 :
  print(num*i)
  i+=1
  """
  #PRINT [1,4,9,16,25,36,49,64,81,100] USING LOOPS

"""
num = [1,4,9,16,25,36,49,64,81,100] #IT IS CALLED TRAVERSE (TRAVELLING IN LIST,TUPPLES ETC USING LOOPS)

print(len(num))

idx = 0
while idx< len(num) :
  print(num[idx])
  idx +=1
"""
#SEARCH FOR A NUMBER X IN THIS TUPLE USING LOOP
#(1,4,9,16,25,36,49,64,81,100)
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