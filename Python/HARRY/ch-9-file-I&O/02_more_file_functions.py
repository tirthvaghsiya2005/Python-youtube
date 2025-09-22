f = open("myfile.txt")
lines = f.readlines()
print(lines,type(lines))
f.close()
# The above code closes the file after reading.
# The above code opens a file named "myfile.txt" in read mode and reads all the lines into a list called "lines".