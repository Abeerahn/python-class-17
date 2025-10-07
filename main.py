#write in file using with(funtion)
with open ('test.txt', 'w') as file:
 file.write("Hello! i am penguin and ia m 1 yr old.")
file.close()

#slipt file into words 
with open('test.txt', 'r') as file: 
 data = file.readlines()
 print ("words in this file are...")
 for line in data:
  word=line.split()
  print(word)
file.close()
