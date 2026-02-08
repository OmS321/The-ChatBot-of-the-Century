#A faux chatbot
#After some messages, your "free trial" ends

c = 0
messageList = []

while c != 10:
    message = input("Hello! How do you do? ")
    messageList.append(message)
    c += 1
    
    #"list" tells the program to display a list of the current messages
    if message == "list":
        print(messageList) 
    
    if c%5 == 0:
      print("You have written", c, "out of 10 messages in your free trial.")
    
    if c == 10:
        print("Your free trial of 10 messages has ended. Please purchase a basic plan.")
        break