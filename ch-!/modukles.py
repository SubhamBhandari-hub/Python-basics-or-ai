import os
# selects the path file which u want to list
path = "."
# Used the os module to list the directory content
contents = os.listdir(path)
# prints the contents of the directory
for item in contents:
    print(item)