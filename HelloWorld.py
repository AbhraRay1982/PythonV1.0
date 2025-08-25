import os
print("Hello World")
red_bucket="RED"
del red_bucket
#print (red_bucket)
f = open("C:/Users/ABHRA RAY/Desktop/ABHRA/Python/demofile.txt")
##print(f.read(10))
print(f.readline())
for x in f:
    print(x)

f.close()

if os.path.exists("C:/Users/ABHRA RAY/Desktop/ABHRA/Python/demofile.txt"):
  os.remove("C:/Users/ABHRA RAY/Desktop/ABHRA/Python/demofile.txt")
  print("The file removed")
else:
  print("The file does not exist")