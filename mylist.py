mylist=["prashant", "ashish", "komal","ankush","Ashish",77,"sandip", 60.52,"prashant"]
# print(mylist)
# print(type(mylist))
# print(mylist[0])
# print(mylist[1])
# print(mylist[2])
# print(mylist[-1])
# print(mylist[2:5])
# print(mylist[:5])
# print(mylist[1:])
# print(mylist[1:8:2])
# print(mylist[:])
# print(mylist[::-1])

# mylist.append('harsh')
# mylist.append("laxman") #to add elements in the array "APPEND"
# print(mylist)

# mylist.remove("sandip") 
# print(mylist)

# newlist=mylist.copy() #cloning same list will be print in new list
# print(mylist)
# print(newlist)

# mylist=[['prashant','jha'],['85,56'],[440022,"yyy"]]
# print("example of multidimensional list:")
# print(mylist)
# #print(mylist[row][col])
# print(mylist[0][0])     # [  0     1]
# print(mylist[0][1])       0 ['prashat',  'jha']
# print(mylist[1][0])       1 [85       ,    56]
# print(mylist[2][0])       2[]
# print(mylist[2][1])

# list1=["prashant", "jha"]
# print(list1*2)
# list2=[50,25.50]
# print(list1+list2)

# list2=[50,25.40,'prashant']
# #del list2[2] #particular value delete
# del list2
# print(list2)

# list2=[50,25.40,'prashant']
# list2.clear()
# print(list2)

# name="prashant"
# print(name)
# myname=list(name)#typecasting
# print(myname)

# #reverse=2 :decending
# #sorting example
# mylist=[44,22,77,0,9,88]
# #mylist.sort() asending
# mylist.sort(reverse=True) #desending
# print(mylist)

# math=50
# phy=50
# print(id(math))
# print(id(phy))
 # id function used to return address of variable same memory address return karega to save memory it will check if this vlaue exist in memory if it does then return the same value

# mylist=[44,33,22,77,0,9,88] #alising means assingning one variable reference to another variable
# newlist=mylist
# print(id(mylist))
# print(id(newlist))

#looping two types of special operator membership operator: 2 type: 1. in(present in collection data type) (value present or not)2. not in 
# name='prashant'
# print('Z' in name)
# print('Z' not in name)

# for i in range(1,10,2): #if below 6 then print;(startinng point, end point, ittreation)
#     print(i)

# for i in range(1,11): #decending
#     print(i*2) #2 ka table


# for i in range(1,11): #decending {wrong hai}
#     print(i*2," ",i*3," ", i*4)
   
#     print(i*11," ", i*12," ",i*13)

#simple if
#wap to accept any digit and check that pos,neg,zero
# no=int(input("Enter any digit:"))
# if no>0:
#     print('positive')
# if no<0:
#     print('negative')
# if no==0:
#     print('zero')

#wap to accept day and check working and weekend days
# days=(input("Enter any day:"))
# if days=="Saturday" or "Sunday":
#     print('weekend')
# else:
#     print('working day')

#wap to accept 3 paper marks and calculate total, percentage anf of percentage <=60 then he /she is eligible for placemanet


# math=int(input("Enter marks math:"))
# phy=int(input("Enter marks phy:"))
# sci=int(input("Enter marks sci:"))
# marks= (math+phy+sci)
# percentage=marks/3.0
# print(marks)
# print(percentage)
# if marks>=60:
#     print('eleigible')
# else:
#     print('not eligible')

#wap to accept 5 different value in 5 diff variable and check max value and print by using simple if statement

a=int(input("Enter value:"))
b=int(input("Enter value:"))
c=int(input("Enter value:"))
d=int(input("Enter value:"))
e=int(input("Enter value:"))
if a>b and a>c and a>d and a>e:
    print('a is max')
if b>a and b>c and b>d and b>e:
    print('b is max')
if c>a and c>b and c>d and c>e:
    print('c is max')
if d>a and d>b and d>c and d>e:
    print('d is max')


