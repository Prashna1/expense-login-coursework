# import time
# with open('sample.txt','r') as f:
#     for i in f:
#         print(i)
#         time.sleep(3)


# def extract_firstwords(filename):
#     items=[]
#     with open (filename, 'r')as file:
#         for line in file:
#             items=line.strip().split()
#             if items:
#                 first_words.append(words[0])


# Copy contents of a.txt to b.txt using context manager

# with open("a.txt", "r") as source_file, open("b.txt", "w") as f1:
#     for i in f1:
#         f1.write(line)
# print("File copied successfully.")

# line_count = 0

# with open("story.txt", "r") as f:
#     for line in f:
#         line_count += 1

# print("Total number of lines:", line_count)



# with open("employees.txt", "r") as source_file, open("management.txt", "w") as target_file:
#     for line in source_file:
#         if "Python" in line:
#             target_file.write(line)



root = Tk()
name = Label(root, text = “Name”). grid(row = 0, column = 0)
e1 = Entry(root).grid(row = 0, column = 1)
password = Label(root, text = “Password”). grid(row = 1, column = 0)
e2 = Entry(root) .grid(row = 1, column = 1)
submit = Button(root, text = “Submit”). grid(row = 4, column = 1)from tkinter import *
root=Tk()
root.title("Login")
root.iconbitmap('iconnn.ico')
root .geometry("300x400")
root.resizable(0,0)
lbl=Button(text="Login")