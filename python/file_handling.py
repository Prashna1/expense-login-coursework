
# with open('python.txt')as f:
#     result=f.read()
#     print(result)


# items=['ram','shyam','hari']

with open('python.txt','r')as f,open('python.txt','w') as f1:
    for i in f:
        f1.write(i)
        
