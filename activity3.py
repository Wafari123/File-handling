# program to count number of lines in a file
#open a file 
file = open('Codingal.txt', 'r')
counter = 0

# reading from file
content = file.read()
# splitting content into lines and storing them in a list
lines = content.split('/n')

for i in lines:
    if i:
        counter += 1
print("This is the number of lines in the file:", counter)
print("Counter")