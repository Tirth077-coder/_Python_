#PRINT ALL THE ODD NUMBERS FROM 1 TO 15 USING LOOPS

i = 1
while i<=15:
  if(i%2==0):
    i+=1
    continue
  print(i)
  i+=1