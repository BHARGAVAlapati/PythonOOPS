class Message:
  
    message_counter = 1
    def __init__(self,sender,content):
        self.sender = sender
        self.content = content
        global message_counter
        m_id = message_counter
        message_counter += 1
    
    def __str__(self):
        return f"sender : {self.sender} , content : {self.content}"
     
class Chatroom:
    def __init__(self,chatroomName):
        self.chatroomName= chatroomName
        self.users =[]
        self.messages =[]

    def add_user(self,user):
        self.users.append(user)

    def del_user(self,user):
        self.users.remove(user)
    
    def broadcast(self,sender,content):
        message = Message(sender ,content)
        self.messages.append(message)
        print(message)

    def show_chatHistory(self):
        print(f"chat history of room: {self.name}")
        for i in self.messages:
            print(i)
            print()
    

class User:
    def __init__(self,username):
        self.username =username
        self.chatroom =None

    def joinChatroom(self,chatroom):    
        

