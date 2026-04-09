#DAY 7

#WA function to sort a dict by keys or values in accending or decending order
#sample output:{"c":3,"B":2,"A":1}
# D={"":3,"B":2,"A":1}
# ascending=dict(sorted(D.items()))
# descending=dict(sorted(D.items(),reverse=True))
# print("ascending oredr",ascending)
# print("descending order",descending)


#WA function to remove all elements from dict
#sample output:{"C":3,"B":2,"C":1}
#output={}
# dict={"C":3,"B":2,"C":1}
# dict={}
# print(dict)


#count the number of non empty values in a dict
#input:{"A":1,"B":"","C":3,"D":None,"E":"Five"}
#output=number of non empty values :3


#Queue ----------------------------


# def findBiggestNumber(array):
#     firstvalue=array[0]  #firstvalue=2
#     for i in range(1,len(array)):       #====>O(N)
#         if array[i]>firstvalue:         #====>O(1)
#             firstvalue=array[i]         #====>O(1)
#     return firstvalue
# array=[2,4,5,6,7,1,3,4,5,6]
# print(findBiggestNumber(array))



#wipro Question

# def specialSym(s):
#     count=0
#     for i in s:
#         if not i.isalnum():
#             count+=1
#     return count

# str="gaggg54@#vscsd!s"
# print(specialSym(str))


#wipro question
# import math
# number = int(input("enter number here: "))
# b = []
# for i in range(number):
#     val1 = int(input("enter values: "))
#     b.append(val1)
# print(b)
# count = 0
# for num in b:
#     root = math.isqrt(num)
#     if root * root == num:
#         count += 1
# print(count)



#Linear Search---------------------
#Binary Search---------------------
 
#Linear Search---------------------------------
# def linearSearch(array,target):
#     for i in range(len(array)):     #============>O(n)
#         if array[i]==target:     #===========>O(1)
#             return i             #===========>O(1)
#     return -1                   #===========>O(1)

# array=[1,2,3,4,5,6,7,8,9]
# target=55             # 4 we have to search
# result=linearSearch(array,target)
# if result==-1:
#     print("Not found")
# else:
#     print("Elements found at index no=",result)    



#Binary search---------------
#binary search is faster than linear search---------

#Binary Search
#Binary  search is faster that linear search
#Works only for sorted array


# def binarySearch(array,target):
#     # mid=len(array)//2
#     start=0
#     end=len(array)-1
#     while start<=end:
#         mid=(start+end)//2
#         if array[mid]==target:
#             return mid
#         elif array[mid]<target:
#             start=mid+1
#         else:
#             end=mid-1    
#     return -1

# sorted_array=[1,2,3,4,5,6,7,8,9,10]
# target=9
# result=binarySearch(sorted_array,target)
# if result==-1:
#     print("Element not found")
# else:
#     print("Element found at index=",result)
 
    

#Linked List------------------------
 
# class Node:
#     def __init__(self,data):
#          self.data=data    #instance var
#          self.next=None

# class LinkedList:
#      def __init__(self):
#           self.head=None

# linkedlist=LinkedList()

# linkedlist.head=Node(5)  #first Node
# second         =Node(10)
# third          =Node(15)
# fourth         =Node(20)

# print(linkedlist.head.next)
# print(second.next)
# print(third.next)
# print(fourth.next)


# #linking part
# linkedlist.head.next=second
# second.next=third
# third.next=fourth

# #display linkedlist
# while linkedlist.head!=None:
#      print("|",linkedlist.head.data,"|",linkedlist.head.next,end=" ")
#      linkedlist.head=linkedlist.head.next



#queue with size--------------------------------------
# import sys
# class Queue:
#     def __init__(self,queuesize):
#         self.queuelist=[]
#         self.queuesize=queuesize#stack created
    
#     def isFull(self):
#         if len(self.queuelist)==self.queuesize:
#             return True
#         else:
#             return False
    
#     def Enqueue(self,value):
#         if self.isFull():
#             print("queue is full")
#         else:
#             self.queuelist.append(value)
    
    
#     def displayQueue(self):
#         print("---------------------")
#         print(self.queuelist)
#         print("----------------------")
    
#     def isEmpty(self):
#         if self.queuelist==[]:
#             return True
#         else:
#             return False
        
#     def Dequeue(self):
#         if self.isEmpty():
#             print("queue is empty:")
#         else:
#             return self.queuelist.pop(0)
    
#     def deleteQueue(self):  #delete the queue
#         self.queuelist=None
#         return"queue is deleted"
        
#     def peek(self): #It retrun first element of queue
#         if self.isEmpty():
#             return "queue is empty"
#         else:
#             return self.queuelist[0] #slicing of list
        
# size=int(input("enter the size of queue:"))
# queueobj=Queue(size) #queue object has creted

# while True:
#     print("1.Enqueue element in queue:")
#     print("2.Display queue element:")
#     print("3.queue is empty:")
#     print("4.Dequeue operation:")
#     print("5.delete queue:")
#     print("6.peek operation:")
#     print("7.Exit")

#     choice=int(input("enter your choice:"))
    
#     if choice==1:
#         val=int(input("enter value for queue:"))
#         queueobj.Enqueue(val)

#     elif choice==2:
#         queueobj.displayQueue()
#     elif choice==3:
#         print(queueobj.isEmpty())
#     elif choice==4:
#         print(queueobj.Dequeue())
#     elif choice==5:
#         print(queueobj.deleteQueue())
#     elif choice==6:
#         print(queueobj.peek())
#     elif choice==7:
#         sys.exit()


