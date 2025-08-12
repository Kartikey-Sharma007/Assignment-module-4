#Task 1: Read a File and Handle Errors

'''try:
    file1 = open('sampl.txt', 'r')
    content = file1.read()
    file1.close()
    print(content)
except FileNotFoundError:
    print(" Error: The file 'sample.txt' does not exist!")
'''











# Task 2: Write and Append Data to a File

'''file1 = open('output.txt', 'w')
a=input('Enter text to write in the file :')
writing_file= file1.write(a)
print("Data successfully written to 'output.txt' file")
file1.close()


file1 = open('output.txt', 'r')
reading_file= file1.read()
print(reading_file)
file1.close()


file1 = open('output.txt', 'a')
b= input('Enter additional text to append:')
appending_file=file1.write("\n")
appending_file = file1.write(b)
file1.close()


file1 = open('output.txt', 'r')
reading_file = file1.read()
print("Final content of 'output.txt':")
print(reading_file)
file1.close()
'''









