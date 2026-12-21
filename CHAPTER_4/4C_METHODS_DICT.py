#DICTIONARY METHODS

#1 TO RETURN ALL KEYS (TO SEE ALL KEYS AVAILABLE)
student = {
  "name" : "tirth",
  "age" : 18,
  "subject" : {
    "maths" : 85,
    "phy" : 90,
    "chem" : 99
  }


}

print(student.keys())
print(list(student.keys()))
print(len(list(student.keys())))

#2 VALUE METHOD TO RETURN ALL VALLUES

print(student.values())
print(list(student.values()))

#3 ITEM METHOD IT RETURNS ALL KEY PAIRS AS TUPLES

print(student.items())

pairs = list(student.items())
print(pairs[0])

#4 GET METHOD TO RETURN ITS KEYS VALUE

#d[key] = value

print(student.get("name"))

#5 UPDATE METHOD ADD NEW KEY VALUE PAIRS TO OUR DICTIONARY

student.update({"city" : "ahm"})
print(student)