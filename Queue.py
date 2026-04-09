# ##Queue:
# import sys   

# class Queue:
#     def __init__(self, queueSize):
#         self.queueList = []
#         self.queueSize = queueSize

#     def isFull(self):
#         if len(self.queueList) == self.queueSize:
#             return True
#         else:
#             return False
    

#     def Enqueue(self, value):
#         if self.isFull():
#             print("Queue is Full")
#         else:
#             self.queueList.append(value)

#     def displayQueue(self):
#         print("-------- Stack Elements --------")
#         print(self.queueList)
#         print("--------------------------------")

#     def isEmpty(self):
#         if self.queueList == []:
#             return True
#         else:
#             return False

#     def Dequeue(self):
#         if self.isEmpty():
#             return "Queue is Empty"
#         else:
#             return self.queueList.pop(0)

#     def deleteQueue(self): #delete the queue
#         self.queueList = []
#         return "Queue is deleted"

#     def peek(self):#it returns first element of queue 
#         if self.isEmpty():
#             return "Queue is Empty"
#         else:
#             return self.queueList[0]  


# # Create stack object
# size = int(input("Enter the size of queue: "))
# QueueObj = Queue(size)        

# # Menu loop
# while True:
#     print("1. Enqueu Element in queue")
#     print("2. Display queue Elements")
#     print("3. Check queue is Empty")
#     print("4. Dequeue operation")
#     print("5. Delete queue")
#     print("6. Peek operation")
#     print("7. Exit")

#     choice = int(input("Enter Your choice: "))

#     if choice == 1:
#         val = int(input("Enter the value to push: "))
#         QueueObj.Enqueue(val)

#     elif choice == 2:
#         QueueObj.displayQueue()

#     elif choice == 3:
#         print(QueueObj.isEmpty())

#     elif choice == 4:
#         print( QueueObj.Dequeue())

#     elif choice == 5:
#         print(QueueObj.deleteQueue())

#     elif choice == 6:
#         print(QueueObj.peek())   

#     elif choice == 7:
#         sys.exit()