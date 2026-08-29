#open and write
'''f=open('D:\\python_file\\example.txt','w')
f.write("WELCOME TO PYTHON FILE")
f.close()'''


#2nd method to open and write the file
'''with open('D:\\python_file\\example1.txt','w') as f2:
    f2.write('This is my basic class. \n')
    f2.write('Waiting for advance class')'''


#read the file 1st method
'''f=open('D:\\python_file\\example.txt','r')
line1=f.readlines()
f.seek(0)
line2=f.read(7)
print(type(line1))
print(line2)
f.close()'''


#2nd method read the file 1st method
'''with open('D:\\python_file\\example.txt')as f3:
    print(f3.tell())
    f3.seek(5)
    lines=f3.read(10)
    print(lines)   #with open close file itself
    f3.seek(5)
    print(f3.tell())
    print(f3.read())'''

#read method using import of OS
'''import os
if os.path.exists('D:\\python_file\\example1.txt'):
    os.remove('D:\\python_file\\example.txt') #to remove the file which is already save
else:
    print('The file does not exist')'''


#same method with error handling
'''try:
    with open('D:\\python_file\\example.txt', 'r') as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("The file does not exist!")
else:
    print("File Found")'''

