#Error handling

#syntax error
'''for i in range(10):
print(i)'''


'''a=int(input("a value"))
b=int(input"b value"))
print(a//b)'''

#logical error
'''a=10
b=20
if a<b:
    print("true")'''

'''a=10
b=20
if a>b:
    print("true")'''

#Exception handling
while True:
    
    a=int(input(" a value"))
    b=int(input("b value"))
    try:
        c=a//b
        print(c)
    except:
        print("exception is raised")
    else:
        print("no exception")
    finally:
        print("program ends....")
