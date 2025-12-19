# Python provides several ways to manipulate files. And there are some methods how python handle files.

# Opening file

# Before we can perform any operation on a file we must first open it.
# Python provides the open() function to Open file. It takes two arguments the name of the file and the mode in which the file should be opened.
# The mode can be 'r' For reading and 'W' for writing or 'a' for appending


# By default, the open() function return a file object that can be used to read from or write to the file, depending on the mode.

# Modes in file

# There are various modes in which we can open files.

# 1. read(r): This mode opens the file for reading only gives an error if the file does not exist. This is the default mode if no mode is passed as a parameter
f = open('myfile.txt', 'r')

text = f.read()
print(text)
f.close()

# 2. write (w): This mode opens the file for writing only and creates a new file if the file does not exist.
f = open('myfile.txt1','w')
f.write("Hello, world")
# 3. append(a): This mode opens the file for appending only and creates a new file if the file does not exist
f = open(' myfile.txt1','a')
f.write("how are you")

# 4. create(x): This mode creates a file and gives an error if the file already exists.

# 5. text(t): Apart From these modes we also need to specify how the file must be handled. 
# t Mode is used to handle text file. t refers to the text mode. 
# There Is there no difference between r and rt or w and wt says text mode is default. The default mode 'r' (open for reading text synonym of rt).

# 6. binary(b): Used to handle binary files(images, pdfs, etc).

# Closing a File
# It is important to close a file after we are doe with it, This releases the resource
f.close()

# The 'with' Statement

# We can use the best statement to automatically close the file after we are done with it.

with open('myfile.txt', 'a') as f:
    f.write("Hey, i am inside with ")

# readlines() method

# The real line method reads a single line from the file if we want to read multiple lines we can use a loop.

f = open('myfile2.txt','r')
i = 0
while True:
    i = i + 1
    line = f.readline()
    if not line:
        break
    
    m1 = int(line.split(",")[0])
    m2 = int(line.split(",")[1])
    m3 = int(line.split(",")[2])
    
    print(f"Marks of student {i} in maths is: {m1}")
    print(f"Marks of student {i} in maths is: {m2*2}")
    print(f"Marks of student {i} in maths is: {m3}")
    print(line)
    
# writelines() methods

# The Writelines() method in Pytho writes a sequence of strings to a file. 
# The sequence can be any iterable object such as at lists or tuple.

f = open('myfile3.txt', 'w')

lines = ['line 1\n','line 2\n','line 3\n']

f.writelines(lines)
f.close()

# This will write the strings in their lines list to the file myfile3.txt.
# The \n Characters are used to add characters to the end of string.

# Keep in mind that the writelines() Method does not add newline character b/w the string in the sequence
# If we want to add New lines between the strings we can use loop to write each string separately.

f = open('myfile3.txt', 'w')

lines = ['line 1','line 2','line 3']

for line in lines:
    f.writelines(line + '\n')
f.close()

# seek() and tell() function
# In Python the Seek and tell function are used to work with a file object and their position within a file. 
# These functions are part of the built-in io module, Which provides a Consistent interface by reading and writing to various files like objects such as files pipes and in memory buffers.

# The seek function I loves you to move the current position within a file to a specific point.
# The position is specified in bytes and we can move either forward or backward from the current position.

with open('file.txt','r') as f:
    print(type(f))
    
    f.seek(10)
    
    data = f.read(5)
    print(data)
    
# tell() function

# The tell() function returns the current position within the file in bytes. This can be useful for keeping track of your location within the file or for seeking to a specific position relative to the current position.

with open('file.txt','r') as f:
    print(type(f))
    
    f.seek(10)
    
    print(f.tell())
    data = f.read(5)
    print(data)
    
# truncate() function

# When we open a file in python using the open function we can specify the mode in which we want to open the file.
# If we specify the mode as W or A the file is opened in a write mode and we can write the file .
# However if we want to truncate the file to a specific size we can use the truncate function.



with open('sample.txt','w') as f:
    f.write('hello world!')
    f.truncate(5)
    
with open('sample.txt','r') as f:
    print(f.read())